"""Read-only dashboard for the Ghana Food Price & Inflation Intelligence System."""

import logging
import sqlite3
from contextlib import closing
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

DATABASE = Path(__file__).resolve().parents[1] / "data" / "processed" / "prices.sqlite"
PAGES = ("Summary", "Overview", "Trends", "Market Comparison", "Forecast", "Alerts", "Inflation Link")
COLORS = ["#087f5b", "#b55616", "#3161a3", "#90509b", "#947016", "#256d79", "#ad3e51"]
MARKET_ORDER = ["Accra", "Bolgatanga", "Kumasi", "Sekondi/Takoradi", "Techiman", "Wa"]
MODEL_NAMES = {"naive": "Naïve baseline", "sarima": "SARIMA", "random_forest": "Random Forest"}

st.set_page_config(page_title="Ghana Food Price & Inflation Intelligence System", page_icon="🌾", layout="wide")
st.markdown(
    """
    <style>
      .block-container {max-width: 82rem; padding-top: 2.25rem; padding-bottom: 3rem;}
      [data-testid="stMetric"] {background: rgba(8,127,91,.08); border: 1px solid rgba(8,127,91,.2);
        border-radius: 12px; padding: .9rem 1rem;}
      [data-testid="stSidebar"] {border-right: 1px solid rgba(8,127,91,.18);}
      @media(max-width: 640px) {.block-container {padding-top: 3.5rem;}}
    </style>
    """, unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def load_tables(path, modified):
    with closing(sqlite3.connect(Path(path).as_uri() + "?mode=ro", uri=True)) as db:
        return {
            table: pd.read_sql_query(f"SELECT * FROM {table}", db)
            for table in ("historical_trends", "seasonality", "volatility", "market_comparison",
                          "forecast_runs", "forecasts", "model_metrics", "alert_details",
                          "inflation_comparison", "inflation_correlations", "data_quality_report",
                          "price_index")
        }


def chart(figure, key):
    figure.update_layout(margin={"l": 12, "r": 12, "t": 35, "b": 20},
                         legend={"orientation": "h", "y": -0.23})
    st.plotly_chart(figure, width="stretch", key=key, config={"displaylogo": False})


def display_table(frame, key, label="Download CSV"):
    st.dataframe(frame, hide_index=True, width="stretch")
    st.download_button(label, frame.to_csv(index=False).encode("utf-8"), f"{key}.csv", "text/csv", key=key)


PLAIN = {
    "overview": (
        "<b>In plain words:</b> this page is your home screen. It shows the <b>latest food prices</b> "
        "we have for every market and food, and how much data we collected overall. "
        "Prices are in <b>GH₵ per kilogram (GHS/kg)</b> — Ghana cedis for every kilo — so a price is "
        "fair to compare even if one seller uses a 50kg bag and another sells singles."
    ),
    "trends": (
        "<b>In plain words:</b> this page shows <b>how prices moved over time</b>. "
        "Switch the measure to see <b>MoM (month-on-month = vs last month)</b> or "
        "<b>YoY (year-on-year = vs the same month last year)</b> as a percentage. "
        "A spike means prices jumped that month; a flat line means they barely moved."
    ),
    "market": (
        "<b>In plain words:</b> this page answers <b>“where is it cheapest?”</b> Pick a food and a month, "
        "and the bars show the price per kilo in each market. A longer bar = more expensive there. "
        "Useful for deciding where to buy or sell."
    ),
    "forecast": (
        "<b>In plain words:</b> this page shows what our models <b>predicted prices would do</b> "
        "1–3 months ahead, tested on a full year of data they never saw. "
        "<b>MAE (mean absolute error)</b> = the average miss in cedis per kilo — lower is better. "
        "The simple “repeat last month's price” model won, which is an honest finding."
    ),
    "alerts": (
        "<b>In plain words:</b> this page lists <b>unusual price moves the system flagged automatically</b>. "
        "The <b>z-score</b> measures how strange a change is compared to that market's own recent history — "
        "the bigger it is, the stranger the move. A flag means “worth a look”, not “something bad will happen”."
    ),
    "inflation": (
        "<b>In plain words:</b> this page compares our food-price index against <b>official inflation "
        "numbers from the government (GSS)</b>. If market prices moved first, they would “lead” inflation. "
        "The link is weaker than expected — itself an honest finding about wholesale vs consumer prices."
    ),
}


def plain_intro(key):
    """Show a plain-language intro box when Simple mode is on."""
    if st.session_state.get("simple_mode", True):
        with st.container(border=True):
            st.markdown(PLAIN[key], unsafe_allow_html=True)


def fact(lines):
    """Plain-language 'what this means' card stating the actual numbers on screen."""
    if not st.session_state.get("simple_mode", True):
        return
    with st.container(border=True):
        st.markdown(
            "<b>What this page is telling you:</b><br>" + "<br>".join(lines),
            unsafe_allow_html=True,
        )


def range_filter(min_date, max_date):
    dates = st.sidebar.date_input("Date range", (min_date, max_date), min_value=min_date, max_value=max_date)
    if len(dates) != 2:
        st.info("Select a start and end date to update the results.")
        st.stop()
    return tuple(pd.Timestamp(date).strftime("%Y-%m-%d") for date in dates)


def scope(frame, markets, commodities, dates):
    return frame.loc[
        frame["market"].isin(markets)
        & frame["commodity_group"].isin(commodities)
        & frame["date"].between(*dates)
    ].copy()


def overview(rows, alerts, quality, price_index):
    observed = rows.loc[rows["value_status"].eq("observed")]
    e = price_index.dropna(subset=["index_value"]) if not price_index.empty else price_index
    latest_index = e.sort_values("date").iloc[-1] if len(e) else None
    lines = []
    if len(observed):
        last_row = observed.sort_values("date").iloc[-1]
        lines.append(
            f"• The most recent price we have: <b>{last_row['commodity_group']} in "
            f"{last_row['market']} cost GH₵{last_row['price_per_kg_ghs']:.2f} per kg</b> "
            f"in {pd.Timestamp(last_row['date']):%b %Y}."
        )
    if latest_index is not None:
        pct = (latest_index["index_value"] / 100 - 1) * 100
        lines.append(
            f"• The food basket index is now <b>{latest_index['index_value']:.0f}</b> — "
            f"rice & yam prices are about <b>{pct:+.0f}%</b> vs the base year (100 = base)."
        )
    lines.append(
        f"• We have <b>{len(observed):,}</b> price records across <b>{observed['market'].nunique()}</b> "
        f"markets and <b>{observed['commodity_group'].nunique()}</b> food groups."
    )
    fact(lines)
    plain_intro("overview")
    a, b, c, d = st.columns(4)
    a.metric("Markets reporting", observed["market"].nunique())
    b.metric("Observed prices", len(observed))
    c.metric("Flagged price movements", len(alerts.drop_duplicates(["series_id", "date"])))
    d.metric("Food basket index", f"{latest_index['index_value']:.1f}" if latest_index is not None else "N/A",
             help=f"Base {latest_index['base_period']} = 100" if latest_index is not None else None)
    st.subheader("Latest available prices")
    latest = observed.sort_values("date").drop_duplicates("series_id", keep="last")
    display_table(latest[["market", "commodity_group", "date", "price_per_kg_ghs", "source_id"]],
                  "latest-prices", "Download latest prices")
    st.subheader("Fixed-basket food price index")
    st.caption("Rice and yam across four markets, equal weights. Gaps indicate months without full coverage.")
    if not e.empty:
        fig = px.line(e.sort_values("date"), x="date", y="index_value",
                      labels={"date": "Month", "index_value": "Index"},
                      title="Fixed-basket index over time")
        fig.add_hline(y=100, line_dash="dash", line_color="gray", annotation_text="Base = 100")
        chart(fig, "overview-basket")
    st.subheader("Data coverage")
    selected = quality.loc[quality["series_id"].isin(rows["series_id"])].copy()
    selected["completeness_pct"] = selected["completeness"] * 100
    st.caption("Coverage is measured over the full history of each selected series.")
    display_table(selected[["market", "commodity_group", "observed_months", "missing_months", "completeness_pct",
                            "eligibility_reason"]], "data-coverage", "Download coverage report")
    with st.expander("About this data"):
        st.markdown(
            "- **Source**: `Ghana_Food_Price_vs_Inflation_Master.xlsx` (WFP wholesale food prices, GHS/kg), "
            "plus the August 2015 WFP supplement and official GSS inflation reference values.\n"
            "- **Scope**: six Ghanaian wholesale markets, seven commodity groups, 2006–2023.\n"
            "- **Forecasts**: historical backtest only — projections start after each series' last observation; "
            "accuracy is measured on a held-out test period.\n"
            "- **Alerts**: flag unusual month-on-month moves for review; they are not predictions of causes."
        )


def trends(rows):
    lines = []
    if "mom_pct" in rows.columns and not rows.empty:
        latest_month = rows["date"].max()
        month_rows = rows.loc[rows["date"].eq(latest_month)].dropna(subset=["mom_pct"])
        if len(month_rows):
            top = month_rows.loc[month_rows["mom_pct"].idxmax()]
            bot = month_rows.loc[month_rows["mom_pct"].idxmin()]
            lines = [
                f"• In <b>{pd.Timestamp(latest_month):%b %Y}</b>, the biggest jump was <b>"
                f"{top['commodity_group']} in {top['market']} ({top['mom_pct']:+.1f}% vs the month before)</b>.",
                f"• The biggest drop was <b>{bot['commodity_group']} in {bot['market']} "
                f"({bot['mom_pct']:+.1f}%)</b> — prices fall as well as rise.",
                "• Each line is one market-and-food pair; where lines sit close together, prices are similar across markets.",
            ]
    fact(lines)
    plain_intro("trends")
    st.subheader("Historical price trends")
    indicator = st.radio("Measure", ("Price (GHS/kg)", "Month-on-month change (%)", "Year-on-year change (%)"),
                         horizontal=True)
    metric = dict(zip(("Price (GHS/kg)", "Month-on-month change (%)", "Year-on-year change (%)"),
                      ("price_per_kg_ghs", "mom_pct", "yoy_pct")))[indicator]
    ordered = rows.sort_values("date").assign(series=rows["market"] + " · " + rows["commodity_group"])
    chart(px.line(ordered, x="date", y=metric, color="series", color_discrete_sequence=COLORS,
                  labels={"date": "Month", metric: indicator, "series": "Series"}), "price-trends")
    st.caption("Gaps show unavailable observations or missing calendar comparisons.")
    st.subheader("Seasonality and volatility")
    stats = rows.assign(calendar_month=pd.to_datetime(rows["date"]).dt.month)
    seasonal = stats.groupby(["market", "commodity_group", "calendar_month"], as_index=False).agg(
        median_price_ghs_per_kg=("price_per_kg_ghs", "median"),
        median_change_pct=("mom_pct", "median"), contributing_changes=("mom_pct", "count"),
    )
    volatility = rows.groupby(["market", "commodity_group"], as_index=False).agg(
        monthly_change_std_pct=("mom_pct", "std"), contributing_changes=("mom_pct", "count"),
    )
    display_table(seasonal, "seasonality", "Download seasonality")
    display_table(volatility, "volatility", "Download volatility")
    st.download_button("Download historical series", rows.to_csv(index=False), "historical-series.csv", "text/csv")


def market_comparison(rows):
    st.subheader("Compare market prices")
    available = rows.loc[rows["value_status"].eq("observed")]
    if available.empty:
        st.info("There are no observed prices in this selection.")
        return
    commodity = st.selectbox("Comparison commodity", sorted(available["commodity_group"].unique()))
    available = available.loc[available["commodity_group"].eq(commodity)]
    month = st.selectbox("Comparison month", sorted(available["date"].unique(), reverse=True))
    matched = available.loc[available["date"].eq(month)].sort_values("price_per_kg_ghs")
    if len(matched) > 1:
        cheap = matched.loc[matched["price_per_kg_ghs"].idxmin()]
        dear = matched.loc[matched["price_per_kg_ghs"].idxmax()]
        gap = ((dear["price_per_kg_ghs"] / cheap["price_per_kg_ghs"]) - 1) * 100 if cheap["price_per_kg_ghs"] else 0
        fact([
            f"• In <b>{pd.Timestamp(month):%b %Y}</b>, <b>{commodity} was cheapest in "
            f"{cheap['market']} at GH₵{cheap['price_per_kg_ghs']:.2f}/kg</b>.",
            f"• The same food cost most in <b>{dear['market']} at GH₵{dear['price_per_kg_ghs']:.2f}/kg</b> "
            f"— a <b>{gap:.0f}% gap</b> between markets.",
            "• Longer bar = higher price per kilo that month.",
        ])
    plain_intro("market")
    st.caption(f"{len(matched)} selected markets reporting · Wholesale, GHS/kg")
    chart(px.bar(matched, x="market", y="price_per_kg_ghs", color_discrete_sequence=[COLORS[0]],
                 labels={"market": "Market", "price_per_kg_ghs": "GHS/kg"}), "market-prices")
    display_table(matched[["market", "date", "commodity_group", "price_per_kg_ghs", "source_id"]],
                  "market-comparison", "Download comparison")


def forecast(rows, runs, predictions, metrics):
    st.subheader("Historical price forecasts")
    st.caption("Projections start after each series' last observation. Accuracy comes from the separate held-out test.")
    eligible = runs.loc[runs["phase"].eq("historical_forecast") & runs["series_id"].isin(rows["series_id"])]
    choices = rows.loc[rows["series_id"].isin(eligible["series_id"]), ["series_id", "market", "commodity_group"]]
    labels = {row.series_id: f"{row.market} · {row.commodity_group}" for row in choices.drop_duplicates().itertuples()}
    if not labels:
        st.info("There are no trained rice or yam models for this selection.")
        return
    chosen = st.selectbox("Forecast series", sorted(labels, key=labels.get), format_func=labels.get)
    history = rows.loc[rows["series_id"].eq(chosen)].sort_values("date").tail(24)
    future = predictions.merge(eligible.loc[eligible["series_id"].eq(chosen)], on="run_id")
    if not future.empty:
        t_min, t_max = future["target_month"].min(), future["target_month"].max()
        p_min, p_max = future["prediction"].min(), future["prediction"].max()
        last_actual = history["price_per_kg_ghs"].iloc[-1]
        hist_end = history["date"].max()
        fact([
            f"• Standing at <b>{pd.Timestamp(hist_end):%b %Y}</b>, the models project "
            f"<b>{labels.get(chosen, chosen)}</b> from <b>{pd.Timestamp(t_min):%b %Y} to "
            f"{pd.Timestamp(t_max):%b %Y}</b>: predicted range <b>GH₵{p_min:.2f}–GH₵{p_max:.2f}/kg</b>.",
            f"• Last real price: <b>GH₵{last_actual:.2f}/kg</b>. "
            "The shaded band on SARIMA shows its uncertainty range.",
        ])
    plain_intro("forecast")
    figure = go.Figure()
    figure.add_scatter(x=history["date"], y=history["price_per_kg_ghs"], name="Observed", line={"color": COLORS[0]})
    for color, (model, forecast_rows) in zip(COLORS[1:], future.groupby("model")):
        forecast_rows = forecast_rows.sort_values("target_month")
        error = None
        if forecast_rows["upper_bound"].notna().all():
            error = {"type": "data", "symmetric": False,
                     "array": forecast_rows["upper_bound"] - forecast_rows["prediction"],
                     "arrayminus": forecast_rows["prediction"] - forecast_rows["lower_bound"]}
        figure.add_scatter(x=forecast_rows["target_month"], y=forecast_rows["prediction"],
                           name=MODEL_NAMES[model], mode="lines+markers", error_y=error,
                           line={"color": color, "dash": "dash"})
    figure.update_layout(xaxis_title="Month", yaxis_title="GHS/kg")
    chart(figure, "forecast-plot")
    display_table(future[["model", "forecast_origin", "target_month", "horizon", "prediction",
                          "lower_bound", "upper_bound"]], "forecasts", "Download forecasts")
    st.subheader("Prediction check — how the models scored")
    accuracy = metrics.merge(runs.loc[runs["series_id"].eq(chosen)], on="run_id")
    display_table(accuracy[["model", "training_cutoff", "horizon", "target_count", "mae", "rmse", "mape"]],
                  "forecast-accuracy", "Download test metrics")
    if not accuracy.empty:
        acc = accuracy.copy()
        acc["model"] = acc["model"].map(lambda m: MODEL_NAMES.get(m, m))
        fig = px.bar(acc, x="horizon", y="mae", color="model", barmode="group",
                     labels={"horizon": "Forecast horizon (months)", "mae": "MAE (GHS/kg)",
                             "model": "Model"},
                     title="Held-out MAE by model and horizon")
        chart(fig, "forecast-accuracy-chart")
        st.caption("Lower MAE is better. The naïve baseline is intentionally simple and often hard to beat.")
    test_runs = runs.loc[(runs["series_id"].eq(chosen)) & (runs["phase"].eq("test"))]
    test_preds = predictions.loc[predictions["run_id"].isin(test_runs["run_id"])]
    if not test_preds.empty:
        origin = test_preds["forecast_origin"].max()
        check = test_preds.loc[
            test_preds["forecast_origin"].eq(origin) & test_preds["horizon"].eq(1)
        ].merge(test_runs[["run_id", "model"]], on="run_id")
        price_map = (
            rows.loc[rows["series_id"].eq(chosen)]
            .set_index("date")["price_per_kg_ghs"]
            .to_dict()
        )
        lines = [
            f"• Check point <b>{pd.Timestamp(origin):%b %Y}</b> — what each model predicted "
            "1 month ahead, and what the price actually was:"
        ]
        for r in check.itertuples():
            actual = price_map.get(r.target_month)
            actual_txt = f"GH₵{actual:.2f}" if pd.notna(actual) else "no reading"
            lines.append(
                f"　- {MODEL_NAMES.get(r.model, r.model)} predicted <b>GH₵{r.prediction:.2f}/kg</b> "
                f"— actual was <b>{actual_txt}/kg</b>."
            )
        lines.append("• The chart above averages this kind of miss across the whole check year.")
        if not accuracy.empty:
            mae_by_model = accuracy.groupby("model")["mae"].mean().sort_values()
            best_code, best_mae = mae_by_model.index[0], mae_by_model.iloc[0]
            worst_mae = mae_by_model.iloc[-1]
            lines.append(
                f"• <b>Most accurate model: {MODEL_NAMES.get(best_code, best_code)}</b> — average miss "
                f"<b>GH₵{best_mae:.2f}/kg</b>, vs <b>GH₵{worst_mae:.2f}/kg</b> for the weakest."
            )
            cutoff = pd.Timestamp(test_runs["training_cutoff"].iloc[0]).strftime("%Y-%m-%d")
            test_observed = rows.loc[
                rows["series_id"].eq(chosen)
                & rows["date"].gt(cutoff)
                & rows["value_status"].eq("observed")
            ].sort_values("date")
            if len(test_observed) > 1:
                prices = test_observed["price_per_kg_ghs"]
                avg_move = prices.pct_change().abs().mean() * 100
                if best_code == "naive":
                    why = ("prices moved little from month to month during the check year, so "
                           "'repeat last month's price' stayed closest to reality")
                elif best_code == "sarima":
                    why = "it picked up the steady trend and seasonal pattern better than the others"
                else:
                    why = "its use of recent prices and calendar months matched the movements best"
                lines.append(
                    f"• <b>Why it won:</b> {why} — the average month-on-month move was "
                    f"~{avg_move:.1f}% across the check year."
                )
        if not future.empty:
            proj = future.groupby("target_month")["prediction"].mean().sort_index()
            first_p, last_p = float(proj.iloc[0]), float(proj.iloc[-1])
            change = (last_p / first_p - 1) * 100 if first_p else 0.0
            t0, t1 = pd.Timestamp(proj.index[0]), pd.Timestamp(proj.index[-1])
            if change > 2:
                lines.append(
                    f"• <b>What this means ahead:</b> the models expect prices to keep rising — about "
                    f"<b>{change:+.0f}%</b> from {t0:%b %Y} to {t1:%b %Y}."
                )
                lines.append(
                    "• <b>Suggested response:</b> if prices keep climbing, buyers may want to stock "
                    "staples earlier and sellers can review their margins — but treat this as a "
                    "short-range signal, not a certainty."
                )
            elif change < -2:
                lines.append(
                    f"• <b>What this means ahead:</b> the models expect prices to ease — about "
                    f"<b>{change:+.0f}%</b> from {t0:%b %Y} to {t1:%b %Y}."
                )
                lines.append(
                    "• <b>Suggested response:</b> if prices are falling, avoid overstocking and buy "
                    "closer to when you need it; sellers should watch for thinner margins."
                )
            else:
                lines.append(
                    f"• <b>What this means ahead:</b> the models expect prices to stay broadly flat "
                    f"({change:+.0f}%) from {t0:%b %Y} to {t1:%b %Y} — normal stocking is reasonable."
                )
        fact(lines)


def alerts_page(alerts):
    st.subheader("Historical alerts")
    methods = st.multiselect("Alert methods", ["rolling_z_score", "isolation_forest"],
                             default=["rolling_z_score", "isolation_forest"])
    alerts = alerts.loc[alerts["method"].isin(methods)].sort_values("date", ascending=False)
    if not alerts.empty:
        biggest = alerts.loc[alerts["change_pct"].abs().idxmax()]
        sev_counts = alerts["severity"].value_counts().to_dict()
        fact([
            f"• Biggest flag in this view: <b>{biggest['commodity_group']} in {biggest['market']} "
            f"moved {biggest['change_pct']:+.1f}% in {pd.Timestamp(biggest['date']):%b %Y}</b> "
            f"({str(biggest['method']).replace('_', ' ')}).",
            f"• Severity split: <b>{sev_counts.get('high', 0)} high</b>, "
            f"{sev_counts.get('moderate', 0)} moderate, {sev_counts.get('review', 0)} review.",
            "• Each dot is one flagged month — clusters mean several markets moved unusually together.",
        ])
    plain_intro("alerts")
    if alerts.empty:
        st.info("There are no alerts in this selection.")
    else:
        timeline = alerts.copy()
        timeline["month"] = pd.to_datetime(timeline["date"]).dt.to_period("M").dt.to_timestamp()
        fig = px.scatter(
            timeline, x="month", y="change_pct", color="severity", symbol="method",
            hover_data={"series_id": True, "market": True, "commodity_group": True,
                        "date": True, "change_pct": ":.1f"},
            labels={"month": "Month", "change_pct": "Month-on-month change (%)",
                    "severity": "Severity", "method": "Method"},
            title="Alert timeline — month-on-month price changes",
        )
        fig.add_hline(y=0, line_color="gray", line_width=1)
        fig.update_traces(marker=dict(size=9, opacity=0.75))
        chart(fig, "alert-timeline")
    st.caption("Both methods can flag the same month. A flag identifies a price movement for review.")
    display_table(alerts[["date", "market", "commodity_group", "change_pct", "severity", "method", "explanation"]],
                  "alerts", "Download alerts")


def inflation_page(inflation, correlations, dates):
    st.subheader("Food prices and inflation")
    st.caption("The fixed basket uses rice and yam from four markets. Base year 2008 = 100.")
    measure = st.radio("Change period", ("Year-on-year", "Month-on-month"), horizontal=True)
    period = "yoy" if measure == "Year-on-year" else "mom"
    basis = st.radio("Inflation basis", ("Verified GSS only", "Workbook or official supplement"), horizontal=True)
    verified = basis == "Verified GSS only"
    food = f"gss_food_inflation_{period}_pct"
    field = f"{food}_verified_value_pct" if verified else food
    rows = inflation.loc[inflation["date"].between(*dates)].sort_values("date")
    if not rows.empty:
        last = rows.iloc[-1]
        basket_val = last[f"{period}_pct"]
        gss_val = last[field]
        gss_txt = f"{gss_val:+.1f}%" if pd.notna(gss_val) else "no official value"
        fact([
            f"• Latest month shown: <b>{pd.Timestamp(last['date']):%b %Y}</b> — our basket changed "
            f"<b>{basket_val:+.1f}%</b> ({'year-on-year' if period == 'yoy' else 'month-on-month'}) "
            f"while {'verified' if verified else 'workbook/supplement'} GSS food inflation was <b>{gss_txt}</b>.",
            "• When the two lines move together, market prices and official inflation tell the same story; "
            "gaps mean they measure different things (wholesale vs consumer prices).",
        ])
    plain_intro("inflation")
    figure = go.Figure()
    figure.add_scatter(x=rows["date"], y=rows[f"{period}_pct"], name="Fixed basket", line={"color": COLORS[0]})
    figure.add_scatter(x=rows["date"], y=rows[field], name=basis,
                       mode="markers" if verified else "lines", line={"color": COLORS[1]})
    figure.update_layout(xaxis_title="Month", yaxis_title="Change (%)")
    chart(figure, "inflation-link")
    st.subheader("Full-history lag comparisons")
    summary = correlations.loc[
        correlations["measure"].eq(period)
        & correlations["inflation_basis"].eq("verified" if verified else "workbook_or_supplement")
    ]
    st.caption("Pearson correlations use paired calendar months. At least three pairs are required.")
    display_table(summary, "inflation-correlations", "Download lag comparisons")
    st.download_button("Download plotted data", rows.to_csv(index=False), "inflation-comparison.csv", "text/csv")


def summary_page(tables):
    """Executive summary: the whole project story on one page."""
    trends = tables["historical_trends"]
    alerts = tables["alert_details"]
    runs = tables["forecast_runs"]
    metrics = tables["model_metrics"]
    inflation = tables["inflation_comparison"]
    index = tables["price_index"]

    st.title("Executive Summary")
    st.caption(
        "Ghana Food Price & Inflation Intelligence — what the data shows, what the models found, "
        "and how reliable the predictions are. Historical prototype; data ends July 2023."
    )
    st.divider()

    # ── Section 1: the data in numbers ──────────────────────────────────
    st.subheader("The data")
    st.markdown(
        "Wholesale food prices reported by WFP across six Ghanaian markets — Accra, Kumasi, "
        "Techiman, Bolgatanga, Sekondi/Takoradi and Wa — for seven staples (rice, yam, plantain, "
        "beans, gari, meat, tomatoes), January 2006 to July 2023. All prices are comparable "
        "because they are normalized to **Ghana cedis per kilogram**."
    )
    observed = trends.loc[trends["value_status"].eq("observed")]
    a, b, c, d = st.columns(4)
    a.metric("Markets", observed["market"].nunique())
    b.metric("Price observations", f"{len(observed):,}")
    c.metric("Food groups", observed["commodity_group"].nunique())
    e = index.dropna(subset=["index_value"]) if not index.empty else index
    first_idx = e.sort_values("date").iloc[0] if len(e) else None
    last_idx = e.sort_values("date").iloc[-1] if len(e) else None
    d.metric("Basket index (latest)", f"{last_idx['index_value']:.0f}" if last_idx is not None else "N/A",
             help="Fixed basket of rice & yam, 4 markets. Base year = 100.")

    if not e.empty:
        fig = px.line(e.sort_values("date"), x="date", y="index_value",
                      labels={"date": "Month", "index_value": "Index"},
                      title="Fixed-basket food price index — 100 means 'average for the base year'")
        fig.add_hline(y=100, line_dash="dash", line_color="gray")
        chart(fig, "summary-basket")
        st.caption(
            "The index tracks the combined price of rice and yam across four markets. "
            "When the line rises, staple food got more expensive that month."
        )

    # ── Section 2: headline findings ────────────────────────────────────
    st.subheader("What we found")
    col1, col2, col3 = st.columns(3)

    change = None
    if first_idx is not None and last_idx is not None and first_idx["index_value"]:
        change = (last_idx["index_value"] / first_idx["index_value"] - 1) * 100
    with col1:
        st.metric("Staple prices", f"{change:+.0f}%" if change is not None else "N/A",
                  "vs first basket reading", delta_color="off")
        st.caption("The basket index measures how much rice & yam prices moved overall.")

    alerts_2022 = alerts.loc[pd.to_datetime(alerts["date"]).dt.year.eq(2022)] if not alerts.empty else alerts
    with col2:
        st.metric("Alerts in 2022", len(alerts_2022) if not alerts_2022.empty else 0,
                  "unusual price moves flagged")
        st.caption("Both detection methods agreed the 2022 cost-of-living surge was real.")

    test_metrics = metrics.merge(runs[["run_id", "model"]], on="run_id", how="inner")
    test_metrics = test_metrics.loc[test_metrics["run_id"].str.endswith("-test")]
    mae_by_model = (test_metrics.groupby("model")["mae"].mean().sort_values()
                    if not test_metrics.empty else pd.Series(dtype=float))
    best_model = mae_by_model.index[0] if len(mae_by_model) else None
    with col3:
        st.metric("Best forecasting model", {"naive": "Naïve baseline", "sarima": "SARIMA",
                                             "random_forest": "Random Forest"}.get(best_model, best_model or "N/A"))
        st.caption(f"Lowest average error on unseen data (MAE {mae_by_model.iloc[0]:.2f} GHS/kg)." if len(mae_by_model) else "")

    if len(mae_by_model):
        fig = px.bar(mae_by_model.reset_index().rename(columns={"index": "model", 0: "mae"}),
                     x="model", y="mae",
                     labels={"model": "Model", "mae": "Mean absolute error (GHS/kg)"},
                     title="Forecast accuracy — lower is better (held-out test period)")
        fig.update_layout(showlegend=False)
        chart(fig, "summary-mae")
        st.caption(
            "All three models predicted 1–3 months ahead on data they never saw during training. "
            "The simple 'tomorrow = today' baseline won — an honest result we report rather than hide."
        )

    # ── Section 3: alerts over time ─────────────────────────────────────
    st.subheader("When prices moved unusually")
    st.markdown(
        "The alert system flags months where a price change was unusual **for that series' own history** — "
        "not just 'big', but 'bigger than this market usually does'."
    )
    if not alerts.empty:
        by_year = (alerts.assign(year=pd.to_datetime(alerts["date"]).dt.year)
                   .groupby("year").size().reset_index(name="alerts"))
        fig = px.bar(by_year, x="year", y="alerts",
                     labels={"year": "Year", "alerts": "Flagged price movements"},
                     title="Alerts per year — watch 2022")
        chart(fig, "summary-alerts-year")
        st.caption(
            "Alerts cluster around known events — especially the 2022 food-price surge documented across Ghana."
        )

    # ── Section 4: food prices vs inflation ─────────────────────────────
    st.subheader("Do food prices drive inflation?")
    st.markdown(
        "We compared our fixed-basket price changes against official GSS food inflation, "
        "testing whether market prices move *before* official inflation (lags 0–3 months)."
    )
    if not inflation.empty:
        plot = inflation[["date", "yoy_pct", "gss_food_inflation_yoy_pct"]].dropna()
        fig = go.Figure()
        fig.add_scatter(x=plot["date"], y=plot["yoy_pct"], name="Fixed basket YoY %", line={"color": COLORS[0]})
        fig.add_scatter(x=plot["date"], y=plot["gss_food_inflation_yoy_pct"],
                        name="GSS food inflation YoY %", line={"color": COLORS[1], "dash": "dash"})
        fig.update_layout(title="Basket price changes vs official food inflation (year-on-year)",
                          xaxis_title="Month", yaxis_title="YoY change (%)")
        chart(fig, "summary-inflation")
        st.caption(
            "The lines broadly move together but the correlation is modest — wholesale market prices and "
            "consumer inflation measure different baskets at different stages of the supply chain."
        )

    # ── Section 5: honest limitations ───────────────────────────────────
    st.subheader("What this does NOT claim")
    for line in [
        "**Not live** — the data ends July 2023. This is a historical prototype, not current monitoring.",
        "**Wholesale, not retail** — market prices differ from what consumers pay in shops.",
        "**Forecasts are backtests** — models were scored on a past year they never saw; they are not guarantees.",
        "**Alerts flag, not predict causes** — an alert means 'unusual move, worth a look'.",
        "**Coverage is partial** — only rice and yam met the quality bar for forecasting; other series are shown but not modeled.",
    ]:
        st.markdown(f"- {line}")

    # ── Downloadable summary ────────────────────────────────────────────
    summary_stats = pd.DataFrame([
        {"metric": "markets", "value": observed["market"].nunique()},
        {"metric": "observed_price_rows", "value": len(observed)},
        {"metric": "commodity_groups", "value": observed["commodity_group"].nunique()},
        {"metric": "basket_index_first", "value": first_idx["index_value"] if first_idx is not None else None},
        {"metric": "basket_index_last", "value": last_idx["index_value"] if last_idx is not None else None},
        {"metric": "alerts_2022", "value": len(alerts_2022)},
        {"metric": "best_model", "value": best_model},
        {"metric": "best_model_mae", "value": mae_by_model.iloc[0] if len(mae_by_model) else None},
    ])
    st.download_button("Download summary stats", summary_stats.to_csv(index=False).encode("utf-8"),
                       "executive-summary.csv", "text/csv", key="summary-download")


def main():
    st.title("Ghana Food Price & Inflation Intelligence System")
    if not DATABASE.is_file():
        st.error("The project database is missing. Follow the build commands in the README.")
        return
    try:
        tables = load_tables(str(DATABASE), DATABASE.stat().st_mtime_ns)
    except (OSError, sqlite3.Error, pd.errors.DatabaseError):
        logging.getLogger(__name__).exception("Could not read dashboard results")
        st.error("The dashboard could not read the saved results. Check the database and build steps in the README.")
        return
    prices = tables["historical_trends"]
    first = pd.Timestamp(prices["date"].min()).date()
    latest = pd.Timestamp(prices.loc[prices["value_status"].eq("observed"), "date"].max()).date()
    st.caption(f"Historical prototype · Last observed prices {latest:%B %Y} · Ghanaian wholesale markets")
    st.sidebar.header("Explore")
    page = st.sidebar.radio("Page", PAGES)
    st.session_state["simple_mode"] = st.sidebar.toggle("Simple explanations", value=True)
    dates = range_filter(first, latest)
    if page == "Inflation Link":
        inflation_page(tables["inflation_comparison"], tables["inflation_correlations"], dates)
        return
    if page == "Summary":
        summary_page(tables)
        return

    markets = st.sidebar.multiselect("Markets", MARKET_ORDER, default=MARKET_ORDER)
    options = sorted(prices["commodity_group"].unique())
    commodities = st.sidebar.multiselect("Commodities", options, default=options if page != "Trends" else ["Rice"])
    rows = scope(prices, markets, commodities, dates)
    alerts = scope(tables["alert_details"], markets, commodities, dates)
    if rows.empty:
        st.info("There are no prices for this selection. Change the filters to continue.")
        return
    if page == "Overview":
        overview(rows, alerts, tables["data_quality_report"], tables["price_index"])
    elif page == "Trends":
        trends(rows)
    elif page == "Market Comparison":
        market_comparison(rows)
    elif page == "Forecast":
        forecast(rows, tables["forecast_runs"], tables["forecasts"], tables["model_metrics"])
    else:
        alerts_page(alerts)


if __name__ == "__main__":
    main()
