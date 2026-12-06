import sqlite3
import subprocess
import sys
from contextlib import closing

import pandas as pd

from run_pipeline import ROOT


def test_pipeline_exports_and_rerun(tmp_path):
    command = [sys.executable, str(ROOT / "run_pipeline.py"), "--output-dir", str(tmp_path)]
    subprocess.run(command, check=True)
    csv_files = {path.name: path.read_bytes() for path in tmp_path.glob("*.csv")}
    assert set(csv_files) == {"clean_prices.csv", "monthly_prices.csv", "inflation.csv", "data_quality_report.csv"}
    subprocess.run(command, check=True)
    assert {path.name: path.read_bytes() for path in tmp_path.glob("*.csv")} == csv_files

    clean = pd.read_csv(tmp_path / "clean_prices.csv")
    monthly = pd.read_csv(tmp_path / "monthly_prices.csv")
    inflation = pd.read_csv(tmp_path / "inflation.csv").set_index("date")
    quality = pd.read_csv(tmp_path / "data_quality_report.csv")
    assert len(clean) == 5702
    assert len(monthly) == 4597
    assert len(inflation) == 211
    assert len(quality) == 42
    assert monthly["value_status"].value_counts().to_dict() == {"observed": 3949, "missing": 648}
    assert monthly.loc[monthly["value_status"].eq("missing"), "price_per_kg_ghs"].isna().all()
    assert monthly["source_id"].eq("wfp_august_2015").sum() == 10
    assert clean["market"].eq("Bolga").sum() == 0
    assert clean.loc[clean["market"].eq("Bolgatanga"), "source_market"].eq("Bolga").all()
    assert quality["workbook_observed_months"].sum() == 3939
    assert quality["observed_months"].sum() == 3949

    food = "gss_food_inflation_yoy_pct"
    assert inflation.at["2015-08-01", food] == 7.7
    assert inflation.at["2015-08-01", f"{food}_status"] == "official_supplement"
    assert inflation.at["2022-09-01", food] == 38.8
    assert inflation.at["2022-09-01", f"{food}_official_value_pct"] == 37.8
    assert pd.isna(inflation.at["2022-09-01", f"{food}_verified_value_pct"])

    with closing(sqlite3.connect(tmp_path / "prices.sqlite")) as db:
        assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",)
        for table, frame in [("clean_prices", clean), ("monthly_prices", monthly),
                             ("inflation", inflation), ("data_quality_report", quality)]:
            assert db.execute(f"SELECT COUNT(*) FROM {table}").fetchone() == (len(frame),)
        assert db.execute("SELECT COUNT(*) FROM monthly_prices WHERE price_per_kg_ghs IS NULL").fetchone() == (648,)
        assert db.execute("SELECT COUNT(*) FROM forecasts").fetchone() == (0,)
        db.execute("INSERT INTO price_index VALUES ('test', '2015-08-01', '2015', 1, 100, NULL, NULL)")
        db.commit()
    blocked = subprocess.run(command, capture_output=True, text=True)
    assert blocked.returncode != 0
    assert "Existing database has price_index results" in blocked.stderr
    with closing(sqlite3.connect(tmp_path / "prices.sqlite")) as db:
        assert db.execute("SELECT index_value FROM price_index").fetchone() == (100,)
