import pandas as pd

from scripts.historical_analysis import calendar_change, fixed_index


def test_calendar_change_requires_exact_month():
    values = pd.Series([10.0, 12.0, 15.0], index=pd.to_datetime(["2015-07-01", "2015-09-01", "2015-10-01"]))
    change = calendar_change(values, 1)
    assert change.iloc[:2].isna().all()
    assert change.iloc[2] == 25.0


def test_fixed_basket_retains_weights_and_omits_incomplete_months():
    dates = pd.date_range("2020-01-01", periods=13, freq="MS")
    prices = pd.DataFrame([
        (date, market, commodity, 10.0 if date.year == 2020 else 20.0)
        for date in dates
        for market in ("Accra", "Kumasi", "Sekondi/Takoradi", "Techiman")
        for commodity in ("Rice", "Yam")
    ], columns=["date", "market", "commodity_group", "price_per_kg_ghs"])
    prices.loc[prices.index[-1], "price_per_kg_ghs"] = None
    index, components = fixed_index(prices)
    assert components["weight"].sum() == 1
    assert index["index_value"].iloc[:12].eq(100).all()
    assert index["coverage"].iat[-1] == 7 / 8
    assert pd.isna(index["index_value"].iat[-1])
    assert pd.isna(index["yoy_pct"].iat[-1])
