"""Generate historical price alerts from past-only comparisons."""

import sqlite3
from contextlib import closing
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "processed"


def rolling_z_scores(changes):
    prior = changes.shift(1).rolling(12, min_periods=6)
    spread = prior.std()
    return (changes - prior.mean()) / spread.where(spread.gt(0))


def detect_alerts(group):
    group = group.set_index("date").sort_index().asfreq("MS")
    changes = group["mom_pct"]
    scores = rolling_z_scores(changes)
    records = []
    for date, z in scores.loc[scores.ge(2)].items():
        severity = "high" if z >= 3 else "moderate"
        records.append((date, "rolling_z_score", changes.at[date], severity,
                        f"Price rose unusually relative to recent monthly changes (z = {z:.2f}).",
                        z, pd.NaT))
    for year in changes.index.year.unique():
        first = pd.Timestamp(year=year, month=1, day=1)
        reference = changes.loc[changes.index < first].dropna().tail(60)
        current = changes.loc[changes.index.year == year].dropna()
        if len(reference) < 12 or reference.nunique() < 2 or current.empty:
            continue
        model = IsolationForest(n_estimators=64, contamination=0.05, random_state=42)
        model.fit(reference.to_numpy().reshape(-1, 1))
        scores = model.decision_function(current.to_numpy().reshape(-1, 1))
        for date, score in zip(current.index, scores):
            if score < 0:
                records.append((date, "isolation_forest", current.at[date], "review",
                                "Monthly change is unusual compared with prices from earlier years.",
                                score, reference.index[-1]))
    return records


def main():
    rows = []
    with closing(sqlite3.connect(OUTPUT / "prices.sqlite")) as db:
        trends = pd.read_sql_query(
            "SELECT series_id, market, commodity_group, date, mom_pct FROM historical_trends",
            db, parse_dates=["date"],
        )
        for (series_id, market, commodity), group in trends.groupby(["series_id", "market", "commodity_group"]):
            rows.extend((series_id, market, commodity, *alert) for alert in detect_alerts(group))
        alerts = pd.DataFrame(rows, columns=[
            "series_id", "market", "commodity_group", "date", "method", "change_pct",
            "severity", "explanation", "score", "training_cutoff",
        ]).sort_values(["date", "series_id", "method"])
        if not alerts.empty and not np.isfinite(alerts["change_pct"]).all():
            raise ValueError("An alert has no observed change")
        sql = alerts.copy()
        for field in ["date", "training_cutoff"]:
            sql[field] = pd.to_datetime(sql[field]).dt.strftime("%Y-%m-%d")
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            db.execute("DELETE FROM alerts")
            db.executemany(
                "INSERT INTO alerts (series_id, date, method, change_pct, severity, explanation) VALUES (?, ?, ?, ?, ?, ?)",
                sql[["series_id", "date", "method", "change_pct", "severity", "explanation"]].itertuples(index=False, name=None),
            )
        sql.to_sql("alert_details", db, if_exists="replace", index=False)
    alerts.to_csv(OUTPUT / "alerts.csv", index=False, date_format="%Y-%m-%d")
    print("Alerts by method:", alerts["method"].value_counts().to_dict())
    print("2022 alerts:", alerts.loc[alerts["date"].dt.year.eq(2022), "method"].value_counts().to_dict())


if __name__ == "__main__":
    main()
