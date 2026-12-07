"""Inspect the prepared workbook without modifying it."""

from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT.parent / "Ghana_Food_Price_vs_Inflation_Master.xlsx"
GSS_REFERENCE = ROOT / "data" / "reference" / "gss_inflation.csv"
WFP_SUPPLEMENT = ROOT / "data" / "reference" / "wfp_august_2015_prices.csv"
MARKET_KEY = ["date", "market", "commodity_group"]
OBSERVATION_KEY = MARKET_KEY + ["commodity", "unit"]
STAPLES = ["Rice", "Yam", "Plantain", "Beans", "Gari", "Meat", "Tomatoes"]


def compare_inflation(monthly, reference):
    measures = [column for column in monthly if column.startswith("gss_")]
    workbook = monthly.melt(
        id_vars="date", value_vars=measures, var_name="measure", value_name="workbook_value_pct",
    )
    comparison = workbook.merge(reference, on=["date", "measure"], how="outer", validate="one_to_one")
    matched = np.isclose(comparison["workbook_value_pct"], comparison["official_value_pct"], rtol=0, atol=0.000001)
    comparison["status"] = np.select(
        [comparison["official_value_pct"].isna(), comparison["workbook_value_pct"].isna(), matched],
        ["unverified", "official_supplement", "verified"],
        default="discrepancy",
    )
    comparison["verified_value_pct"] = comparison["official_value_pct"].where(
        comparison["status"].isin(["verified", "official_supplement"]),
    )
    return comparison.sort_values(["date", "measure"], ignore_index=True)


def main():
    sheets = pd.read_excel(WORKBOOK, sheet_name=None)
    monthly = sheets["Monthly_Master_2006_2023"]
    market = sheets["Market_Monthly_Master"]
    observations = sheets["WFP_Clean_Observations"]

    for name, frame in sheets.items():
        print(f"\n{name}: {len(frame)} rows")
        if "date" not in frame:
            continue
        months = frame["date"].dt.to_period("M")
        gaps = pd.period_range(months.min(), months.max(), freq="M").difference(months)
        print(f"Months: {months.nunique()} ({months.min()} to {months.max()})")
        print("Missing calendar months:", ", ".join(map(str, gaps)) or "none")
        print("Null columns:", frame.isna().sum().loc[lambda counts: counts > 0].to_dict())
        print("Exact duplicate rows:", int(frame.duplicated().sum()))

    for frame, key in [(monthly, ["date"]), (market, MARKET_KEY), (observations, OBSERVATION_KEY)]:
        print(f"Duplicate keys {key}:", int(frame.duplicated(key).sum()))
    for frame in (market, observations):
        print("Nonpositive prices:", (frame[["reported_price_ghs", "price_per_kg_ghs"]] <= 0).sum().to_dict())

    print("\nSource flags:", observations["priceflag"].value_counts().to_dict())
    print(observations.groupby("unit")["unit_weight_kg"].agg(["size", "min", "max"]).to_string())
    converted = observations["reported_price_ghs"] / observations["unit_weight_kg"]
    print("Matching kilogram conversions:", int(np.isclose(converted, observations["price_per_kg_ghs"]).sum()))
    grouped = observations.groupby(MARKET_KEY)
    print("Groups with mixed units:", int(grouped["unit"].nunique().gt(1).sum()))
    print("Groups with mixed flags:", int(grouped["priceflag"].nunique().gt(1).sum()))
    derived = grouped.agg(
        source_count=("price_per_kg_ghs", "size"),
        source_mean_kg=("price_per_kg_ghs", "mean"),
        source_mean_reported=("reported_price_ghs", "mean"),
    ).reset_index()
    compared = market.merge(derived, on=MARKET_KEY, how="outer", indicator=True, validate="one_to_one")
    print("Aggregate join:", compared["_merge"].value_counts().to_dict())
    for stored, calculated in [
        ("obs_count", "source_count"),
        ("price_per_kg_ghs", "source_mean_kg"),
        ("reported_price_ghs", "source_mean_reported"),
    ]:
        print(f"Matching {stored}:", int(np.isclose(compared[stored], compared[calculated], rtol=0, atol=0.0001).sum()))

    print("\nActive staple counts:", monthly["active_staples_count"].value_counts().to_dict())
    print("Matching available-staple averages:", int(np.isclose(monthly[STAPLES].mean(axis=1), monthly["avg_basket_price_per_kg_ghs"]).sum()))
    for periods, field in [(1, "fpi_mom_pct"), (12, "fpi_yoy_pct")]:
        change = monthly.sort_values("date")["food_price_index"].pct_change(periods) * 100
        print(f"Matching row-based {field}:", int(np.isclose(change, monthly.sort_values("date")[field]).sum()))

    inflation = [column for column in monthly if column.startswith("gss_")]
    joined = market[["date", *inflation]].merge(
        monthly[["date", *inflation]], on="date", suffixes=("_market", "_monthly"), validate="many_to_one",
    )
    for column in inflation:
        print(f"Matching {column}:", int(joined[f"{column}_market"].eq(joined[f"{column}_monthly"]).sum()))
    reference = pd.read_csv(GSS_REFERENCE, parse_dates=["date"])
    comparison = compare_inflation(monthly, reference)
    print("Inflation verification status:", comparison["status"].value_counts().to_dict())
    flagged = comparison.loc[comparison["status"].isin(["official_supplement", "discrepancy"])]
    print(flagged[["date", "measure", "workbook_value_pct", "official_value_pct", "status"]].to_string(index=False))

    supplement = pd.read_csv(WFP_SUPPLEMENT, parse_dates=["date"])
    supplemental_monthly = supplement.groupby(MARKET_KEY).size().reset_index(name="supplemental_count")
    print(f"August 2015 supplement: {len(supplement)} prices across {len(supplemental_monthly)} market–commodity groups")
    print(supplemental_monthly.to_string(index=False))

    coverage = market.groupby(["market", "commodity_group"])["date"].agg(
        first_month="min", last_month="max", observed_months="nunique",
    )
    span = (coverage["last_month"].dt.year - coverage["first_month"].dt.year) * 12
    span += coverage["last_month"].dt.month - coverage["first_month"].dt.month + 1
    coverage["calendar_months"] = span
    coverage["missing_months"] = span - coverage["observed_months"]
    month_numbers = market["date"].dt.year * 12 + market["date"].dt.month
    gaps = (
        market.assign(month_number=month_numbers)
        .sort_values("date")
        .groupby(["market", "commodity_group"])["month_number"]
        .diff()
        .sub(1)
        .fillna(0)
        .astype(int)
    )
    coverage["longest_gap_months"] = gaps.groupby([market["market"], market["commodity_group"]]).max()
    coverage["coverage"] = coverage["observed_months"] / span
    coverage["passes_coverage_screen"] = coverage["observed_months"].ge(36) & coverage["coverage"].ge(0.8)
    print("\nSeries coverage before filling gaps")
    print(coverage.to_string(float_format=lambda value: f"{value:.2%}"))


if __name__ == "__main__":
    main()
