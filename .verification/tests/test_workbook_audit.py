from hashlib import sha256

import numpy as np
import pandas as pd

from scripts.audit_workbook import GSS_REFERENCE, MARKET_KEY, OBSERVATION_KEY, WFP_SUPPLEMENT, WORKBOOK, compare_inflation


def test_original_workbook_and_august_gap():
    assert sha256(WORKBOOK.read_bytes()).hexdigest() == "b7dcaba453066aa4fb59161816e625d771d0bb4dbe185815037a113746c20631"
    worksheets = {
        "Monthly_Master_2006_2023": (210, ["date"]),
        "Market_Monthly_Master": (3939, MARKET_KEY),
        "WFP_Clean_Observations": (5689, OBSERVATION_KEY),
    }
    sheets = pd.read_excel(WORKBOOK, sheet_name=list(worksheets))
    for sheet, (count, key) in worksheets.items():
        frame = sheets[sheet]
        assert len(frame) == count
        assert not frame.duplicated(key).any()
        months = frame["date"].dt.to_period("M")
        calendar = pd.period_range("2006-01", "2023-07", freq="M")
        assert list(calendar.difference(months)) == [pd.Period("2015-08", freq="M")]


def test_official_rates_fill_only_the_inflation_gap_and_flag_discrepancies():
    monthly = pd.read_excel(WORKBOOK, sheet_name="Monthly_Master_2006_2023")
    reference = pd.read_csv(GSS_REFERENCE, parse_dates=["date"])
    comparison = compare_inflation(monthly, reference)
    assert comparison["status"].value_counts().to_dict() == {
        "unverified": 829, "verified": 10, "official_supplement": 4, "discrepancy": 1,
    }
    august = comparison.loc[comparison["date"].eq("2015-08-01")].set_index("measure")
    assert august["workbook_value_pct"].isna().all()
    assert august["verified_value_pct"].to_dict() == {
        "gss_food_inflation_mom_pct": -1.2, "gss_food_inflation_yoy_pct": 7.7,
        "gss_headline_inflation_mom_pct": -0.7, "gss_headline_inflation_yoy_pct": 17.3,
    }
    discrepancy = comparison.loc[comparison["status"].eq("discrepancy")].iloc[0]
    assert discrepancy["date"] == pd.Timestamp("2022-09-01")
    assert discrepancy["workbook_value_pct"] == 38.8
    assert discrepancy["official_value_pct"] == 37.8
    assert pd.isna(discrepancy["verified_value_pct"])


def test_wfp_supplement_matches_workbook_scope_and_does_not_overlap():
    observations = pd.read_excel(WORKBOOK, sheet_name="WFP_Clean_Observations")
    supplement = pd.read_csv(WFP_SUPPLEMENT, parse_dates=["date", "source_date"])
    assert len(supplement) == 13
    assert len(supplement[MARKET_KEY].drop_duplicates()) == 10
    assert supplement["date"].eq("2015-08-01").all()
    assert supplement["source_date"].dt.to_period("M").eq(pd.Period("2015-08", freq="M")).all()
    assert supplement["pricetype"].eq("Wholesale").all()
    assert supplement["currency"].eq("GHS").all()
    assert supplement["reported_price_ghs"].gt(0).all()
    assert supplement["source_url"].notna().all()
    assert not supplement.duplicated(OBSERVATION_KEY).any()
    assert observations.merge(supplement, on=OBSERVATION_KEY).empty
    scope = ["market", "commodity", "commodity_group", "unit", "unit_weight_kg"]
    assert len(supplement.merge(observations[scope].drop_duplicates(), on=scope, validate="many_to_one")) == 13
    np.testing.assert_allclose(supplement["reported_price_ghs"] / supplement["unit_weight_kg"], supplement["price_per_kg_ghs"])
