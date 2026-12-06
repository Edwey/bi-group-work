"""Train and evaluate rice and yam models using chronological per-series splits."""

import json
import sqlite3
import warnings
from contextlib import closing
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from statsmodels.tools.sm_exceptions import ConvergenceWarning
from statsmodels.tsa.statespace.sarimax import SARIMAX
from threadpoolctl import threadpool_limits

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "processed"
MODELS = ("naive", "sarima", "random_forest")
HORIZONS = (1, 2, 3)
MODEL_CONFIGS = {
    "naive": (None,),
    "sarima": (((1, 1, 0), (1, 0, 0, 12)), ((0, 1, 1), (0, 1, 1, 12))),
    "random_forest": (2, 5),
}


def month_after(date, months):
    return date + pd.offsets.MonthBegin(months)


def split_series(prices):
    observed = prices.dropna().index
    return observed[len(observed) * 4 // 5 - 1]


def features(prices):
    return pd.DataFrame({f"lag_{lag}": prices.shift(lag) for lag in (0, 1, 2, 12)}).assign(
        month=prices.index.month,
    )


def fit(model, prices, config):
    if model == "naive":
        return float(prices.dropna().iat[-1])
    if model == "sarima":
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", ConvergenceWarning)
            result = SARIMAX(prices, order=config[0], seasonal_order=config[1]).fit(disp=False, maxiter=80)
        if not result.mle_retvals["converged"]:
            raise ValueError("optimizer did not converge")
        return result
    predictors = features(prices)
    models = {}
    for horizon in HORIZONS:
        rows = predictors.assign(target=prices.shift(-horizon)).dropna()
        if len(rows) < 12:
            raise ValueError(f"fewer than 12 complete training examples at horizon {horizon}")
        model_fit = RandomForestRegressor(n_estimators=80, min_samples_leaf=config, random_state=42)
        models[horizon] = model_fit.fit(rows.drop(columns="target"), rows["target"])
    return models


def predict(model, fitted, history, origin):
    if model == "naive":
        latest = history.dropna().iat[-1]
        return [(float(latest), None, None)] * len(HORIZONS)
    if model == "sarima":
        prediction = fitted.get_forecast(steps=len(HORIZONS))
        return list(zip(prediction.predicted_mean, *prediction.conf_int(alpha=0.05).to_numpy().T))
    predictors = features(history).loc[[origin]]
    if predictors.isna().any(axis=None):
        return []
    return [(float(fitted[horizon].predict(predictors)[0]), None, None) for horizon in HORIZONS]


def rolling_predictions(model, fitted, prices, cutoff, last_origin):
    rows = []
    for origin in pd.date_range(cutoff, last_origin, freq="MS"):
        if model == "sarima" and origin != cutoff:
            fitted = fitted.extend(prices.loc[origin:origin])
        for horizon, (prediction, lower, upper) in enumerate(
            predict(model, fitted, prices.loc[:origin], origin), start=1,
        ):
            if np.isfinite(prediction):
                rows.append((origin, month_after(origin, horizon), horizon, prediction, lower, upper))
    return rows


def tune(model, training, validation_cutoff, failures, series_id):
    if model == "naive":
        return None
    candidates = []
    for config in MODEL_CONFIGS[model]:
        try:
            fitted = fit(model, training.loc[:validation_cutoff], config)
            predictions = rolling_predictions(model, fitted, training, validation_cutoff, training.index[-2])
            errors = [
                abs(prediction - actual)
                for _, target, _, prediction, *_ in predictions
                if pd.notna(actual := training.get(target, np.nan))
            ]
            if not errors:
                raise ValueError("no observed paired validation targets")
            candidates.append((float(np.mean(errors)), config))
        except (ValueError, np.linalg.LinAlgError) as error:
            failures.append((series_id, model, "validation", json.dumps(config), str(error)))
    return min(candidates, key=lambda candidate: candidate[0])[1] if candidates else None


def train_series(series_id, prices, artifacts, runs, forecasts, metrics, splits, failures):
    cutoff = split_series(prices)
    training = prices.loc[:cutoff]
    train_count = training.count()
    validation_cutoff = split_series(training)
    splits.append((series_id, cutoff.date().isoformat(), train_count, prices.count() - train_count,
                   validation_cutoff.date().isoformat()))
    evaluated = {}
    for model in MODELS:
        config = tune(model, training, validation_cutoff, failures, series_id)
        if config is None and model != "naive":
            continue
        for phase, history in (("test", training), ("historical_forecast", prices)):
            origin = history.index[-1]
            run_id = f"{series_id}-{model}-{phase}"
            try:
                fitted = fit(model, history, config)
                last_origin = prices.index[-2] if phase == "test" else origin
                observations = rolling_predictions(model, fitted, prices, origin, last_origin)
                if not observations:
                    raise ValueError("no forecast origins with the required inputs")
                artifact = artifacts / f"{run_id}.joblib"
                joblib.dump(fitted, artifact, compress=3)
                runs.append((run_id, series_id, model, "1", origin.date().isoformat(),
                             phase, json.dumps(config), artifact.relative_to(OUTPUT).as_posix()))
                for forecast_origin, target, horizon, prediction, lower, upper in observations:
                    if phase == "test" and not cutoff < target <= prices.index[-1]:
                        continue
                    actual = prices.get(target, np.nan)
                    row = (run_id, forecast_origin.date().isoformat(), target.date().isoformat(),
                           horizon, prediction, lower, upper, actual)
                    forecasts.append(row)
                    if phase == "test" and pd.notna(actual):
                        evaluated.setdefault(model, {})[(forecast_origin, target, horizon)] = row
            except (ValueError, np.linalg.LinAlgError) as error:
                failures.append((series_id, model, phase, json.dumps(config), str(error)))
    if evaluated:
        common = set.intersection(*(set(rows) for rows in evaluated.values()))
        for model, rows in evaluated.items():
            for horizon in HORIZONS:
                selected = [rows[key] for key in sorted(common) if key[2] == horizon]
                observed = np.array([row[7] for row in selected])
                actual_errors = np.abs(np.array([row[4] for row in selected]) - observed)
                metrics.append((
                    f"{series_id}-{model}-test", horizon, len(selected),
                    float(actual_errors.mean()) if len(selected) else None,
                    float(np.sqrt(np.mean(actual_errors ** 2))) if len(selected) else None,
                    float(np.mean(actual_errors / observed) * 100) if len(selected) else None,
                ))


def main():
    artifacts = OUTPUT / "models"
    artifacts.mkdir(exist_ok=True)
    runs, predictions, metrics, splits, failures = [], [], [], [], []
    with closing(sqlite3.connect(OUTPUT / "prices.sqlite")) as db:
        eligible = pd.read_sql_query(
            "SELECT series_id FROM data_quality_report WHERE passes_coverage_screen = 1 "
            "AND commodity_group IN ('Rice', 'Yam') ORDER BY series_id", db,
        )
        with threadpool_limits(limits=1):
            for series_id in eligible["series_id"]:
                data = pd.read_sql_query(
                    "SELECT date, price_per_kg_ghs FROM monthly_prices WHERE series_id = ? ORDER BY date",
                    db, params=(series_id,), parse_dates=["date"],
                )
                prices = data.set_index("date")["price_per_kg_ghs"].asfreq("MS")
                train_series(series_id, prices, artifacts, runs, predictions, metrics, splits, failures)
                print(f"Completed {series_id}", flush=True)
        frames = {
            "forecast_runs": pd.DataFrame(runs, columns=[
                "run_id", "series_id", "model", "model_version", "training_cutoff", "phase", "configuration", "artifact",
            ]),
            "forecast_predictions": pd.DataFrame(predictions, columns=[
                "run_id", "forecast_origin", "target_month", "horizon", "prediction", "lower_bound", "upper_bound", "actual",
            ]),
            "forecast_metrics": pd.DataFrame(metrics, columns=["run_id", "horizon", "target_count", "mae", "rmse", "mape"]),
            "forecast_splits": pd.DataFrame(splits, columns=[
                "series_id", "training_cutoff", "training_observed", "test_observed", "validation_cutoff",
            ]),
            "model_failures": pd.DataFrame(failures, columns=["series_id", "model", "phase", "configuration", "reason"]),
        }
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            for name in ("forecasts", "model_metrics", "model_runs"):
                db.execute(f"DELETE FROM {name}")
            db.executemany("INSERT INTO model_runs VALUES (?, ?, ?, ?, ?)", [row[:5] for row in runs])
            db.executemany("INSERT INTO forecasts VALUES (?, ?, ?, ?, ?, ?, ?)",
                           [row[:7] for row in predictions])
            db.executemany("INSERT INTO model_metrics VALUES (?, ?, ?, ?, ?, ?)", metrics)
        for name, frame in frames.items():
            frame.to_sql(name, db, if_exists="replace", index=False)
            frame.to_csv(OUTPUT / f"{name}.csv", index=False)
    print(f"Saved {len(runs)} runs, {len(predictions)} predictions, and {len(failures)} fit notes.")


if __name__ == "__main__":
    main()
