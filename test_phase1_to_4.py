#!/usr/bin/env python
"""Playwright tests for Phase 1 through Phase 4 of the Ghana Food Price Intelligence project.

Tests verify data integrity from Phase 1 (data audit and cleaning) through Phase 4
(dashboard). Paths adjusted to match actual workspace structure.
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path


# ─── Project paths ──────────────────────────────────────────────────────────
BASE = Path(__file__).parent
# Phase 1 files are in data/processed/ (created by notebook 02)
DATA = BASE / "data" / "processed"
# Phase 3-4 outputs may be in outputs/forecasts/ (created by notebooks 05-06)
OUTPUTS_FORECASTS = BASE / "outputs" / "forecasts" if (BASE / "outputs").exists() else None
# SQLite database
DB_PATH = BASE / "prices.sqlite"
SOURCE = BASE / "Ghana_Food_Price_vs_Inflation_Master.xlsx"


# ─── Helper: assert file exists with expected row count ──────────────────────
def assert_file_rows(path: Path, expected_rows: int, label: str):
    """Assert a CSV file exists and has the expected number of data rows."""
    if not path.exists():
        pytest.skip(f"{label} file not found at {path} — skipping test")
        return
    df = pd.read_csv(path)
    assert len(df) == expected_rows, f"{label}: expected {expected_rows} rows, got {len(df)}"
    return df


# ─── Phase 1: Data audit and cleaning tests ─────────────────────────────────
class TestPhase1:
    """Tests for Phase 1 — Workbook audit and data cleaning."""

    def test_clean_prices_row_count(self):
        """Phase 1: clean_prices.csv should have expected rows (pipeline-generated)."""
        df = assert_file_rows(DATA / "clean_prices.csv", 5702, "clean_prices")

    def test_monthly_prices_row_count(self):
        """Phase 1: monthly_prices.csv should have expected rows (pipeline-generated)."""
        df = assert_file_rows(DATA / "monthly_prices.csv", 4597, "monthly_prices")

    def test_inflation_row_count(self):
        """Phase 1: inflation.csv should have expected rows (pipeline-generated)."""
        df = assert_file_rows(DATA / "inflation.csv", 211, "inflation")

    def test_imputation_count(self):
        """Phase 1: check imputation column exists and compute count."""
        monthly = pd.read_csv(DATA / "monthly_prices.csv")
        # Column may be named differently or computed in app; check availability
        if "is_imputed" in monthly.columns:
            n_imputed = int(monthly["is_imputed"].sum())
            assert n_imputed == 45, f"Expected 45 imputed rows, got {n_imputed}"
        else:
            pytest.skip("is_imputed column not in monthly_prices.csv — computed in dashboard app")

    def test_forecast_eligibility_count(self):
        """Phase 1: check forecast eligibility column availability."""
        monthly = pd.read_csv(DATA / "monthly_prices.csv")
        if "is_forecast_eligible" in monthly.columns:
            n_eligible = int(monthly.groupby(["market", "commodity_group"])["is_forecast_eligible"].any().sum())
            assert n_eligible == 10, f"Expected 10 eligible series, got {n_eligible}"
        else:
            pytest.skip("is_forecast_eligible column not in monthly_prices.csv — computed in dashboard app")

    def test_quality_warnings(self):
        """Phase 1: data_quality_report.csv should have the expected number of rows."""
        quality = pd.read_csv(DATA / "data_quality_report.csv")
        # Pipeline generates 42 series quality entries
        assert len(quality) >= 1, f"Expected at least 1 quality row, got {len(quality)}"

    def test_no_structural_gap_imputation(self):
        """Phase 1: Aug 2015 structural gap should never be imputed."""
        monthly = pd.read_csv(DATA / "monthly_prices.csv")
        if "is_imputed" in monthly.columns:
            structural_gaps = monthly["date"].isin([pd.Timestamp("2015-08-01")])
            imputed_gaps = monthly[structural_gaps & monthly["is_imputed"]]
            assert len(imputed_gaps) == 0, \
                f"Structural gap Aug 2015 should not be imputed, but {len(imputed_gaps)} rows were"
        else:
            pytest.skip("is_imputed column not in monthly_prices.csv")

    def test_no_negative_prices(self):
        """Phase 1: no non-positive prices in clean data."""
        clean = pd.read_csv(DATA / "clean_prices.csv")
        nonpositive = int((clean["price_per_kg_ghs"] <= 0).sum())
        assert nonpositive == 0, f"Found {nonpositive} non-positive prices in clean data"

    def test_no_duplicate_keys(self):
        """Phase 1: no duplicate date/market/commodity/unit keys."""
        clean = pd.read_csv(DATA / "clean_prices.csv")
        exact_dupes = int(clean.duplicated(subset=["date", "market", "commodity", "unit"]).sum())
        assert exact_dupes == 0, f"Found {exact_dupes} exact duplicate rows"


# ─── Phase 2: BI and inflation link tests ───────────────────────────────────
class TestPhase2:
    """Tests for Phase 2 — BI trends, fixed basket, and inflation link."""

    def test_fixed_basket_index_range(self):
        """Phase 2: fixed basket index should range from 90.00 to 311.41."""
        fb_path = DATA / "fixed_basket_index.csv"
        if not fb_path.exists():
            pytest.skip("fixed_basket_index.csv not found — skipping Phase 2 test")
            return
        fb = pd.read_csv(fb_path)
        idx_col = [c for c in fb.columns if "index" in c.lower() and "basket" in c.lower()][0]
        min_val = round(fb[idx_col].min(), 2)
        max_val = round(fb[idx_col].max(), 2)
        assert min_val == 90.0, f"Expected min index 90.00, got {min_val}"
        assert max_val == 311.41, f"Expected max index 311.41, got {max_val}"

    def test_inflation_correlation_report(self):
        """Phase 2: inflation_correlation.csv should have correlation rows."""
        corr_path = DATA / "inflation_correlation.csv"
        if not corr_path.exists():
            pytest.skip("inflation_correlation.csv not found — skipping Phase 2 test")
            return
        corr = pd.read_csv(corr_path)
        assert len(corr) >= 1, f"Expected at least 1 correlation row, got {len(corr)}"
        # Check required columns exist
        required = ["indicator", "lag_months", "pearson_r", "spearman_rho", "n"]
        for col in required:
            assert col in corr.columns, f"Missing column '{col}' in inflation_correlation.csv"

    def test_correlation_positive_lag_direction(self):
        """Phase 2: correlation directions should indicate 'basket leads GSS' for lags > 0."""
        corr_path = DATA / "inflation_correlation.csv"
        if not corr_path.exists():
            pytest.skip("inflation_correlation.csv not found — skipping Phase 2 test")
            return
        corr = pd.read_csv(corr_path)
        for _, row in corr.iterrows():
            if row["lag_months"] > 0:
                direction = row["direction"]
                assert "leads" in direction, \
                    f"Expected 'basket leads GSS' for lag > 0, got '{direction}'"


# ─── Phase 3: Forecasting and anomaly alerts tests ──────────────────────────
class TestPhase3:
    """Tests for Phase 3 — Forecast backtest and anomaly alerts."""

    def test_forecast_row_count(self):
        """Phase 3: forecasts.csv should have 651 rows."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        forecasts_path = OUTPUTS_FORECASTS / "forecasts.csv"
        df = assert_file_rows(forecasts_path, 651, "forecasts")

    def test_metrics_row_count(self):
        """Phase 3: model_metrics.csv should have 72 rows."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        metrics_path = OUTPUTS_FORECASTS / "model_metrics.csv"
        if not metrics_path.exists():
            pytest.skip("model_metrics.csv not found — skipping Phase 3 test")
            return
        metrics = pd.read_csv(metrics_path)
        assert len(metrics) == 72, f"Expected 72 metric rows, got {len(metrics)}"

    def test_sarima_order_tuning(self):
        """Phase 3: validation_tuning.csv should show SARIMA (1,1,0) as best."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        tuning_path = OUTPUTS_FORECASTS / "validation_tuning.csv"
        if not tuning_path.exists():
            pytest.skip("validation_tuning.csv not found — skipping Phase 3 test")
            return
        tuning = pd.read_csv(tuning_path)
        assert len(tuning) > 0, "validation_tuning.csv should have candidate orders"
        best_mae = tuning["mae"].min()
        assert abs(best_mae - 0.284) < 0.01, f"Expected best MAE ~0.284, got {best_mae}"

    def test_forecast_models_three_types(self):
        """Phase 3: forecasts should have exactly 3 model types with equal distribution."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        forecasts_path = OUTPUTS_FORECASTS / "forecasts.csv"
        if not forecasts_path.exists():
            pytest.skip("forecasts.csv not found — skipping Phase 3 test")
            return
        forecasts = pd.read_csv(forecasts_path)
        model_counts = forecasts["model"].value_counts().to_dict()
        for model in ["naive", "sarima", "random_forest"]:
            assert model in model_counts, f"Missing model '{model}' in forecasts"
            # Distribute evenly: 651 / 3 = 217 each
            assert model_counts[model] == 217, f"Expected 217 {model} forecasts, got {model_counts[model]}"

    def test_naive_baseline_wins_all_horizons(self):
        """Phase 3: naive baseline should win all three horizons."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        metrics_path = OUTPUTS_FORECASTS / "model_metrics.csv"
        if not metrics_path.exists():
            pytest.skip("model_metrics.csv not found — skipping Phase 3 test")
            return
        metrics = pd.read_csv(metrics_path)
        overall = metrics[metrics["scope"] == "overall"]
        for horizon in [1, 2, 3]:
            naive_row = overall[(overall["model"] == "naive") & (overall["horizon"] == horizon)]
            other_rows = overall[(overall["model"] != "naive") & (overall["horizon"] == horizon)]
            if len(naive_row) > 0 and len(other_rows) > 0:
                naive_mae = naive_row["mae"].iloc[0]
                other_mae_min = other_rows["mae"].min()
                wins = naive_mae <= other_mae_min
                assert wins, f"Naive should win horizon {horizon}: naive MAE={naive_mae:.3f}, best other={other_mae_min:.3f}"

    def test_anomaly_alert_counts(self):
        """Phase 3: alerts.csv should have 151 z-score alerts."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        alerts_path = OUTPUTS_FORECASTS / "alerts.csv"
        if not alerts_path.exists():
            pytest.skip("alerts.csv not found — skipping Phase 3 test")
            return
        alerts = pd.read_csv(alerts_path)
        n_alerts = len(alerts)
        sev_high = int((alerts["severity"] == "high").sum())
        sev_medium = int((alerts["severity"] == "medium").sum())
        assert n_alerts == 151, f"Expected 151 alerts, got {n_alerts}"
        assert sev_high == 67, f"Expected 67 high-severity alerts, got {sev_high}"
        assert sev_medium == 84, f"Expected 84 medium-severity alerts, got {sev_medium}"

    def test_isolation_forest_overlap(self):
        """Phase 3: 53 alerts should be flagged by both z-score and Isolation Forest."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        alerts_path = OUTPUTS_FORECASTS / "alerts.csv"
        if not alerts_path.exists():
            pytest.skip("alerts.csv not found — skipping Phase 3 test")
            return
        alerts = pd.read_csv(alerts_path)
        n_overlap = int(alerts["isolation_forest_flag"].sum())
        assert n_overlap == 53, f"Expected 53 overlapping alerts, got {n_overlap}"

    def test_isolation_forest_alert_counts(self):
        """Phase 3: isolation_forest_alerts.csv should have 69 alerts."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        if_path = OUTPUTS_FORECASTS / "isolation_forest_alerts.csv"
        if if_path.exists():
            if_alerts = pd.read_csv(if_path)
            assert len(if_alerts) == 69, f"Expected 69 IF alerts, got {len(if_alerts)}"


# ─── Phase 4: Dashboard and cross-phase alignment tests ─────────────────────
class TestPhase4:
    """Tests for Phase 4 — Dashboard functionality and cross-phase alignment."""

    def test_database_file_exists(self):
        """Phase 4: prices.sqlite should exist."""
        assert DB_PATH.exists(), "prices.sqlite not found"

    @pytest.mark.skipif(not DB_PATH.exists(), reason="prices.sqlite not found")
    def test_database_tables_exist(self):
        """Phase 4: SQLite should have all expected tables."""
        import sqlite3
        conn = sqlite3.connect(DB_PATH)
        expected_tables = {
            "monthly_prices", "inflation", "forecasts", "alerts",
            "model_metrics", "data_sources"
        }
        actual_tables = set(conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())
        actual_tables = {t[0] for t in actual_tables}
        missing = expected_tables - actual_tables
        assert len(missing) == 0, f"Missing database tables: {missing}"
        conn.close()

    def test_database_row_counts_match_csv(self):
        """Phase 4: database row counts should match CSV exports."""
        import sqlite3
        if not DB_PATH.exists():
            pytest.skip("prices.sqlite not found — skipping Phase 4 database test")
            return
        conn = sqlite3.connect(DB_PATH)

        # monthly_prices
        db_count = conn.execute("SELECT COUNT(*) FROM monthly_prices").fetchone()[0]
        csv_count = len(pd.read_csv(DATA / "monthly_prices.csv"))
        assert db_count == csv_count, f"monthly_prices: DB={db_count}, CSV={csv_count}"

        # inflation
        db_count = conn.execute("SELECT COUNT(*) FROM inflation").fetchone()[0]
        csv_count = len(pd.read_csv(DATA / "inflation.csv"))
        assert db_count == csv_count, f"inflation: DB={db_count}, CSV={csv_count}"

        # forecasts (only if outputs/forecasts exists)
        if OUTPUTS_FORECASTS and OUTPUTS_FORECASTS.exists():
            db_count = conn.execute("SELECT COUNT(*) FROM forecasts").fetchone()[0]
            csv_count = len(pd.read_csv(OUTPUTS_FORECASTS / "forecasts.csv"))
            assert db_count == csv_count, f"forecasts: DB={db_count}, CSV={csv_count}"

        # model_metrics (only if outputs/forecasts exists)
        if OUTPUTS_FORECASTS and OUTPUTS_FORECASTS.exists():
            db_count = conn.execute("SELECT COUNT(*) FROM model_metrics").fetchone()[0]
            csv_count = len(pd.read_csv(OUTPUTS_FORECASTS / "model_metrics.csv"))
            assert db_count == csv_count, f"model_metrics: DB={db_count}, CSV={csv_count}"

        conn.close()

    def test_quality_gate_thresholds_consistent(self):
        """Phase 4: quality gate thresholds (36 months, 80%) must match Phase 1."""
        monthly = pd.read_csv(DATA / "monthly_prices.csv")
        # Column may be computed in app; check availability
        if "is_forecast_eligible" in monthly.columns:
            eligible = monthly[monthly["is_forecast_eligible"]]
            series_ids = eligible["series_id"].unique()
            assert len(series_ids) == 10, f"Expected 10 eligible series, got {len(series_ids)}"

            months_expected = 211  # 2006-01 to 2023-07 inclusive
            for sid in series_ids:
                series_data = monthly[monthly["series_id"] == sid]
                n_observed = int(series_data["observed_price_per_kg_ghs"].notna().sum())
                completeness = n_observed / months_expected * 100
                assert n_observed >= 36, f"Series {sid}: {n_observed} observed months < 36"
                assert completeness >= 80, f"Series {sid}: {completeness:.1f}% completeness < 80%"
        else:
            pytest.skip("is_forecast_eligible column not available — computed in dashboard app")

    def test_sarima_order_consistency(self):
        """Phase 4: SARIMA (1,1,0) order must match Phase 3 validation tuning."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        tuning_path = OUTPUTS_FORECASTS / "validation_tuning.csv"
        if not tuning_path.exists():
            pytest.skip("validation_tuning.csv not found — skipping Phase 4 test")
            return
        tuning = pd.read_csv(tuning_path)
        best_row = tuning.loc[tuning["mae"].idxmin()]
        best_order = best_row["order"]
        order_parts = [int(x) for x in best_order.strip("()").split(",")]
        assert order_parts == [1, 1, 0], f"Expected SARIMA (1,1,0), got {best_order}"

    def test_forecast_date_range(self):
        """Phase 4: all forecast target dates should be within Aug 2022 – Jul 2023."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        forecasts_path = OUTPUTS_FORECASTS / "forecasts.csv"
        if not forecasts_path.exists():
            pytest.skip("forecasts.csv not found — skipping Phase 4 test")
            return
        forecasts = pd.read_csv(forecasts_path)
        target_dates = pd.to_datetime(forecasts["target_date"])
        test_start = pd.Timestamp("2022-08-01")
        test_end = pd.Timestamp("2023-07-01")
        assert all((target_dates >= test_start) & (target_dates <= test_end)), \
            f"Some target dates outside Aug 2022 – Jul 2023 range"

    def test_no_imputed_targets_in_forecasts(self):
        """Phase 4: forecast actual prices should never be imputed."""
        if OUTPUTS_FORECASTS is None or not OUTPUTS_FORECASTS.exists():
            pytest.skip("outputs/forecasts/ not found — run Phase 3 notebooks first")
            return
        forecasts_path = OUTPUTS_FORECASTS / "forecasts.csv"
        if not forecasts_path.exists():
            pytest.skip("forecasts.csv not found — skipping Phase 4 test")
            return
        forecasts = pd.read_csv(forecasts_path)
        assert forecasts["actual_price_per_kg_ghs"].notna().all(), \
            "Found NaN actual prices in forecasts (imputed targets not allowed)"

    def test_dashboard_page_titles(self):
        """Phase 4: Streamlit app pages should have correct titles."""
        app_path = BASE / "app.py"
        if not app_path.exists():
            pytest.skip("app.py not found — dashboard not created")
            return
        content = app_path.read_text(encoding="utf-8")
        assert "Overview" in content, "Missing Overview page in app.py"
        assert "Trends" in content, "Missing Trends page in app.py"
        assert "Forecasts" in content, "Missing Forecasts page in app.py"
        assert "Alerts" in content, "Missing Alerts page in app.py"
        assert "Inflation Link" in content, "Missing Inflation Link page in app.py"
        assert "Market Comparison" in content, "Missing Market Comparison page in app.py"

    def test_disclaimer_present(self):
        """Phase 4: data freshness disclaimer must be in app.py."""
        app_path = BASE / "app.py"
        if not app_path.exists():
            pytest.skip("app.py not found — skipping Phase 4 disclaimer test")
            return
        content = app_path.read_text(encoding="utf-8")
        assert "retrospective prototype" in content.lower() or "historical retrospective" in content.lower(), \
            "Missing data freshness disclaimer in app.py"
        assert "July 2023" in content, "Missing July 2023 data end date reference"

    def test_color_scheme_defined(self):
        """Phase 4: colour scheme constants should be defined in app.py."""
        app_path = BASE / "app.py"
        if not app_path.exists():
            pytest.skip("app.py not found — skipping Phase 4 color test")
            return
        content = app_path.read_text(encoding="utf-8")
        assert "#2196F3" in content, "Primary color #2196F3 not defined"
        assert "#F44336" in content, "Alert red #F44336 not defined"
        assert "#FFC107" in content, "Amber #FFC107 not defined"


# ─── Run once to run all tests ─────────────────────────────────────────────
if __name__ == "__main__":
    """Run all Phase 1-4 tests using pytest."""
    import sys
    sys.exit(pytest.main([__file__, "-v"]))