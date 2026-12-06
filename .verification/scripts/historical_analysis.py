"""Calculate historical indicators and the fixed-basket inflation comparison."""

import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "processed"
BASKET_MARKETS = ("Accra", "Kumasi", "Sekondi/Takoradi", "Techiman")
INDEX_VERSION = "rice-yam-four-markets-v1"


def calendar_change(values, months):
    previous = values.shift(months, freq="MS").reindex(values.index)
    return (values / previous - 1) * 100


def historical_tables(prices):
    def changes(group):
        group = group.set_index("date").sort_index()
        values = group["price_per_kg_ghs"].where(group["value_status"].eq("observed"))
        return pd.DataFrame({"mom_pct": calendar_change(values, 1), "yoy_pct": calendar_change(values, 12)})

    calculated = prices.groupby("series_id")[["date", "price_per_kg_ghs", "value_status"]].apply(changes).reset_index()
    trends = prices.merge(calculated, on=["series_id", "date"], validate="one_to_one")
    trends["calendar_month"] = trends["date"].dt.month
    keys = ["series_id", "market", "commodity_group"]
    seasonality = trends.groupby([*keys, "calendar_month"], as_index=False).agg(
        median_price_ghs_per_kg=("price_per_kg_ghs", "median"),
        observed_prices=("price_per_kg_ghs", "count"),
        median_mom_pct=("mom_pct", "median"), mom_count=("mom_pct", "count"),
    )
    volatility = trends.groupby(keys, as_index=False).agg(
        mom_volatility_pct=("mom_pct", "std"), mom_count=("mom_pct", "count"),
    )
    markets = trends.loc[trends["value_status"].eq("observed"),
                        ["date", "market", "commodity_group", "comparison_unit", "price_type", "price_per_kg_ghs"]].copy()
    markets["markets_reporting"] = markets.groupby(
        ["date", "commodity_group", "comparison_unit", "price_type"]
    )["market"].transform("nunique")
    return trends, seasonality, volatility, markets


def fixed_index(prices):
    subset = prices.loc[
        prices["market"].isin(BASKET_MARKETS) & prices["commodity_group"].isin(["Rice", "Yam"])
    ]
    basket = subset.pivot(index="date", columns=["market", "commodity_group"], values="price_per_kg_ghs")
    if basket.shape[1] != 8:
        raise ValueError("The fixed basket requires four markets with rice and yam in each")
    basket = basket.reindex(pd.date_range(prices["date"].min(), prices["date"].max(), freq="MS", name="date"))
    complete = basket.notna().all(axis=1)
    base_year = next((year for year in sorted(basket.index.year.unique())
                      if complete.loc[complete.index.year == year].sum() == 12), None)
    if base_year is None:
        raise ValueError("The basket has no complete calendar year to use as its base")
    base = basket.loc[basket.index.year == base_year].mean()
    weight = 1 / len(base)
    value = (basket / base).sum(axis=1, min_count=len(base)) * 100 * weight
    index = pd.DataFrame({
        "index_version": INDEX_VERSION, "base_period": str(base_year),
        "coverage": basket.notna().mean(axis=1), "index_value": value,
        "mom_pct": calendar_change(value, 1), "yoy_pct": calendar_change(value, 12),
    }).reset_index()
    components = base.rename("base_price_ghs_per_kg").reset_index().assign(
        index_version=INDEX_VERSION, base_period=str(base_year), weight=weight,
    )
    return index, components


def compare_index(index, inflation):
    comparison = index.merge(inflation, on="date", validate="one_to_one")
    by_date = comparison.set_index("date")
    correlations = []
    for measure in ("mom", "yoy"):
        food = f"gss_food_inflation_{measure}_pct"
        for basis, field in (("verified", f"{food}_verified_value_pct"), ("workbook_or_supplement", food)):
            for lag in range(4):
                later = by_date[field].shift(-lag, freq="MS").reindex(by_date.index)
                paired = by_date[[f"{measure}_pct"]].assign(food_change=later).dropna()
                correlations.append({
                    "measure": measure, "inflation_basis": basis, "food_inflation_months_later": lag,
                    "paired_months": len(paired), "pearson_r": paired.iloc[:, 0].corr(paired.iloc[:, 1])
                    if len(paired) >= 3 and paired.nunique().min() >= 2 else None,
                })
    return comparison, pd.DataFrame(correlations)


def export_charts(trends, markets, comparison):
    history = px.line(trends.sort_values("date"), x="date", y="price_per_kg_ghs", color="market",
                      facet_col="commodity_group", facet_col_wrap=2, height=1000,
                      title="Historical wholesale food prices", labels={"price_per_kg_ghs": "GHS/kg"})
    latest = markets["date"].max()
    market_chart = px.bar(markets.loc[markets["date"].eq(latest)], x="market", y="price_per_kg_ghs",
                          color="commodity_group", barmode="group", title=f"Market prices · {latest:%B %Y}",
                          labels={"price_per_kg_ghs": "GHS/kg"})
    market_chart.update_traces(hovertemplate="%{x}<br>%{y:.2f} GHS/kg<extra>%{fullData.name}</extra>")
    link = go.Figure()
    link.add_scatter(x=comparison["date"], y=comparison["yoy_pct"], name="Fixed basket YoY")
    link.add_scatter(x=comparison["date"], y=comparison["gss_food_inflation_yoy_pct_verified_value_pct"],
                     name="Verified GSS food inflation YoY", mode="markers")
    link.update_layout(title="Fixed basket and verified GSS food inflation", yaxis_title="Year-on-year change (%)")
    for name, figure in [("history", history), ("market_comparison", market_chart), ("inflation_link", link)]:
        figure.write_html(OUTPUT / f"{name}.html", include_plotlyjs="cdn")


def main():
    with closing(sqlite3.connect(OUTPUT / "prices.sqlite")) as db:
        prices = pd.read_sql_query("SELECT * FROM monthly_prices ORDER BY series_id,date", db, parse_dates=["date"])
        inflation = pd.read_sql_query("SELECT * FROM inflation", db, parse_dates=["date"])
        trends, seasonality, volatility, markets = historical_tables(prices)
        index, components = fixed_index(prices)
        comparison, correlations = compare_index(index, inflation)
        tables = {
            "historical_trends": trends, "seasonality": seasonality, "volatility": volatility,
            "market_comparison": markets, "basket_components": components, "price_index": index,
            "inflation_comparison": comparison, "inflation_correlations": correlations,
        }
        for name, frame in tables.items():
            frame.to_csv(OUTPUT / f"{name}.csv", index=False, date_format="%Y-%m-%d")
            sql_frame = frame.copy()
            if "date" in sql_frame:
                sql_frame["date"] = sql_frame["date"].dt.strftime("%Y-%m-%d")
            if name == "price_index":
                with db:
                    db.execute("DELETE FROM price_index WHERE index_version = ?", (INDEX_VERSION,))
                    db.executemany(
                        "INSERT INTO price_index (index_version, base_period, coverage, index_value, mom_pct, yoy_pct, date)"
                        " VALUES (?, ?, ?, ?, ?, ?, ?)",
                        sql_frame[["index_version", "base_period", "coverage", "index_value",
                                   "mom_pct", "yoy_pct", "date"]].itertuples(index=False, name=None),
                    )
            else:
                sql_frame.to_sql(name, db, if_exists="replace", index=False)
    export_charts(trends, markets, comparison)
    print(f"Base year {index['base_period'].iat[0]} | complete basket months: {index['index_value'].count()}")
    print(correlations.to_string(index=False))


if __name__ == "__main__":
    main()
