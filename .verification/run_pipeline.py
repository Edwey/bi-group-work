"""Build the processed data and SQLite database from the approved inputs."""

import argparse
import shutil
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

import numpy as np
import pandas as pd

from scripts.audit_workbook import (
    GSS_REFERENCE,
    MARKET_KEY,
    OBSERVATION_KEY,
    ROOT,
    WORKBOOK,
    WFP_SUPPLEMENT,
    compare_inflation,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def standardize_market(frame):
    return frame.assign(
        source_market=frame["market"],
        market=frame["market"].replace({"Bolga": "Bolgatanga"}),
    )


def load_prices():
    observations, market = pd.read_excel(
        WORKBOOK, sheet_name=["WFP_Clean_Observations", "Market_Monthly_Master"],
    ).values()
    supplement = pd.read_csv(WFP_SUPPLEMENT, parse_dates=["date", "source_date"])
    require(supplement["pricetype"].eq("Wholesale").all(), "Unexpected supplemental price type")
    require(supplement["currency"].eq("GHS").all(), "Unexpected supplemental currency")
    fields = ["reported_price_ghs", "unit_weight_kg", "price_per_kg_ghs"]
    for frame in (observations, supplement):
        require(frame[OBSERVATION_KEY].notna().all().all(), "Missing observation key")
        require(frame["date"].dt.is_month_start.all(), "Observation dates must start a month")
        require(frame[fields].gt(0).all().all() and np.isfinite(frame[fields]).all().all(), "Invalid prices or weights")
        require(
            np.allclose(frame["reported_price_ghs"] / frame["unit_weight_kg"], frame["price_per_kg_ghs"]),
            "Price per kg differs from reported price divided by weight",
        )

    observations = observations.assign(
        source_id="workbook", source_sheet="WFP_Clean_Observations", source_row=observations.index + 2,
    )
    supplement = supplement.drop(columns=["pricetype"]).assign(
        year=supplement["date"].dt.year, source_id="wfp_august_2015",
    )
    clean = standardize_market(pd.concat([observations, supplement], ignore_index=True))
    require(not clean.duplicated(OBSERVATION_KEY).any(), "Duplicate prepared or supplemental observation")
    clean = clean.assign(
        currency="GHS", price_type="wholesale",
        conversion_provenance=np.where(clean["unit"].isin(["Bunch", "100 Tubers"]),
                                       "workbook_estimated_weight", "reported_kg_weight"),
    )

    aggregates = clean.groupby([*MARKET_KEY, "source_id"], as_index=False).agg(
        reported_price_ghs=("reported_price_ghs", "mean"),
        price_per_kg_ghs=("price_per_kg_ghs", "mean"),
        obs_count=("price_per_kg_ghs", "size"),
    )
    market = standardize_market(market).assign(source_id="workbook")
    available = market[MARKET_KEY + ["reported_price_ghs", "price_per_kg_ghs", "obs_count", "source_id"]]
    check = available.merge(
        aggregates.loc[aggregates["source_id"].eq("workbook")],
        on=MARKET_KEY + ["source_id"], how="outer", validate="one_to_one",
        suffixes=("", "_calculated"), indicator=True,
    )
    require(check["_merge"].eq("both").all(), "Prepared monthly prices do not match observation keys")
    for field in ["reported_price_ghs", "price_per_kg_ghs", "obs_count"]:
        require(np.allclose(check[field], check[f"{field}_calculated"], rtol=0, atol=0.0001),
                f"Prepared monthly {field} does not reconcile")
    available = pd.concat([available, aggregates.loc[aggregates["source_id"].ne("workbook")]], ignore_index=True)
    require(not available.duplicated(MARKET_KEY).any(), "Supplement overlaps prepared monthly prices")
    return clean.sort_values(OBSERVATION_KEY), available


def build_monthly(available):
    series = available[["market", "commodity_group"]].drop_duplicates().sort_values(["market", "commodity_group"])
    market_slug = series["market"].str.lower().str.replace("/", "-", regex=False)
    series = series.assign(
        series_id=market_slug + "-" + series["commodity_group"].str.lower() + "-ghs-kg-wholesale",
        currency="GHS", comparison_unit="kg", price_type="wholesale",
    )
    observed = available.merge(series, on=["market", "commodity_group"], validate="many_to_one")
    monthly_parts = []
    quality = []
    for series_id, rows in observed.groupby("series_id"):
        first, last = rows["date"].min(), rows["date"].max()
        calendar = pd.date_range(first, last, freq="MS", name="date")
        timeline = rows.set_index("date").reindex(calendar)
        missing = timeline["price_per_kg_ghs"].isna()
        for field in ["series_id", "market", "commodity_group", "currency", "comparison_unit", "price_type"]:
            timeline[field] = rows[field].iat[0]
        timeline["obs_count"] = timeline["obs_count"].astype("Int64")
        timeline["value_status"] = np.where(missing, "missing", "observed")
        timeline["imputation_method"] = None
        monthly_parts.append(timeline.reset_index())

        completeness = len(rows) / len(calendar)
        reasons = []
        if len(rows) < 36:
            reasons.append("Fewer than 36 observed months")
        if completeness < 0.8:
            reasons.append("Completeness below 80%")
        workbook_dates = rows.loc[rows["source_id"].eq("workbook"), "date"]
        workbook_span = len(pd.date_range(workbook_dates.min(), workbook_dates.max(), freq="MS"))
        quality.append({
            "series_id": series_id, "market": rows["market"].iat[0],
            "commodity_group": rows["commodity_group"].iat[0],
            "first_observed_month": first, "last_observed_month": last,
            "calendar_months": len(calendar), "observed_months": len(rows),
            "missing_months": int(missing.sum()),
            "longest_gap_months": int(missing.groupby((~missing).cumsum()).sum().max()),
            "completeness": completeness, "workbook_observed_months": len(workbook_dates),
            "workbook_completeness": len(workbook_dates) / workbook_span,
            "supplemental_months": len(rows) - len(workbook_dates),
            "passes_coverage_screen": not reasons,
            "eligibility_reason": ", ".join(reasons) or "Passes initial coverage screen",
        })
    return pd.concat(monthly_parts, ignore_index=True), pd.DataFrame(quality), series


def build_inflation():
    monthly = pd.read_excel(WORKBOOK, sheet_name="Monthly_Master_2006_2023")
    official = pd.read_csv(GSS_REFERENCE, parse_dates=["date"])
    fields = [column for column in monthly if column.startswith("gss_")]
    require(official["measure"].isin(fields).all(), "Unknown GSS reference measure")
    require(official["date"].dt.is_month_start.all(), "GSS reference dates must start a month")
    require(official["date"].between(monthly["date"].min(), monthly["date"].max()).all(),
            "GSS reference date is outside the workbook period")
    require(np.isfinite(official["official_value_pct"]).all(), "Invalid GSS reference value")
    require(official["source_url"].notna().all(), "Missing GSS reference URL")
    comparison = compare_inflation(monthly, official)
    result = pd.DataFrame(index=pd.date_range(monthly["date"].min(), monthly["date"].max(), freq="MS", name="date"))
    for field in fields:
        values = comparison.loc[comparison["measure"].eq(field)].set_index("date")
        result[field] = values["workbook_value_pct"].combine_first(
            values["official_value_pct"].where(values["status"].eq("official_supplement"))
        )
        for name in ["workbook_value_pct", "official_value_pct", "verified_value_pct", "status", "source_table", "source_url"]:
            result[f"{field}_{name}"] = values[name]
    return result.reset_index()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data" / "processed")
    output = parser.parse_args().output_dir.resolve()
    clean, available = load_prices()
    monthly, quality, series = build_monthly(available)
    tables = {"clean_prices": clean, "monthly_prices": monthly, "inflation": build_inflation(),
              "data_quality_report": quality}
    output.mkdir(parents=True, exist_ok=True)
    database = output / "prices.sqlite"
    if database.exists():
        with closing(sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)) as existing:
            for table in ("price_index", "model_runs", "forecasts", "model_metrics", "alerts"):
                require(existing.execute(f"SELECT 1 FROM {table} LIMIT 1").fetchone() is None,
                        f"Existing database has {table} results. Choose a fresh --output-dir to rebuild step 3.")
    with TemporaryDirectory(dir=output) as tmp:
        staging = Path(tmp)
        for name, frame in tables.items():
            frame.to_csv(staging / f"{name}.csv", index=False, date_format="%Y-%m-%d")
        write_database(staging / "prices.sqlite", tables, series)
        for path in staging.iterdir():
            publish_file(path, output / path.name)
    for name, frame in tables.items():
        print(f"{name}: {len(frame):,} rows")
    print(f"SQLite and CSV outputs written to {output}")


def publish_file(source, destination):
    # Create the published file in its destination directory to inherit that directory's permissions.
    sibling = destination.with_name(f".{destination.name}.{uuid4().hex}.tmp")
    try:
        with source.open("rb") as original, sibling.open("xb") as published:
            shutil.copyfileobj(original, published)
        sibling.replace(destination)
    finally:
        sibling.unlink(missing_ok=True)


def write_database(path, tables, series):
    tables = {
        **tables, "series": series, "markets": series[["market"]].drop_duplicates(),
        "commodities": series[["commodity_group"]].drop_duplicates(),
        "data_sources": pd.DataFrame([
            ("workbook", WORKBOOK.name), ("wfp_august_2015", WFP_SUPPLEMENT.relative_to(ROOT).as_posix()),
            ("gss_reference", GSS_REFERENCE.relative_to(ROOT).as_posix()),
        ], columns=["source_id", "location"]),
    }
    connection = sqlite3.connect(path)
    try:
        with connection:
            for name, frame in tables.items():
                sql_frame = frame.copy()
                for column in sql_frame.select_dtypes(include="datetime").columns:
                    sql_frame[column] = sql_frame[column].dt.strftime("%Y-%m-%d")
                sql_frame.to_sql(name, connection, index=False)
            for table, key in {
                "clean_prices": ", ".join(OBSERVATION_KEY), "monthly_prices": "series_id, date",
                "inflation": "date", "data_quality_report": "series_id", "series": "series_id",
                "markets": "market", "commodities": "commodity_group", "data_sources": "source_id",
            }.items():
                connection.execute(f"CREATE UNIQUE INDEX {table}_key ON {table} ({key})")
            connection.execute("PRAGMA foreign_keys = ON")
            connection.executescript((ROOT / "db" / "schema.sql").read_text(encoding="utf-8"))
            require(connection.execute("PRAGMA integrity_check").fetchone() == ("ok",),
                    "SQLite integrity check failed")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
