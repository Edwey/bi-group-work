#!/usr/bin/env python
"""Ghana Food Price & Inflation Intelligence System - Streamlit Dashboard
Phase 4: Historical retrospective prototype (data ends July 2023).
"""

import pathlib
import sys

# Ensure the base directory is the workspace root
BASE = pathlib.Path(__file__).parent
DATA = BASE / "data" / "processed"
DB_PATH = BASE / "prices.sqlite"
SOURCE = BASE / "Ghana_Food_Price_vs_Inflation_Master.xlsx"

import warnings
warnings.filterwarnings("ignore")

import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sqlite3

st.set_page_config(
    page_title="Ghana Food Price Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Colour palette inspired by Plotly themes in the original notebooks ───
# Selected from the original notebook visualizations for consistency;
# may be adjusted later per user preference.
COLOR_ACTUAL = "#2196F3"       # blue - solid lines for actual prices
COLOR_IMPUTED = "#FFC107"      # amber - dashed/dotted for imputed
COLOR_FORECAST = "#F44336"     # red - markers/shaded for forecasts
COLOR_NAIVE = "#9C27B0"        # purple - baseline indicator
COLOR_BACKGROUND = "#F5F5F5"   # light gray - plot backgrounds
COLOR_TEXT = "#212121"         # dark gray - primary text
COLOR_ALERT_HIGH = "#F44336"   # red
COLOR_ALERT_MEDIUM = "#FFC107" # amber
COLOR_ALERT_LOW = "#8BC341"    # green
COLOR_WORKBOOK = "#607D8B"     # muted blue-gray - source disclaimer

# ─── Helpers ────────────────────────────────────────────────────────────

def load_data():
    """Load processed data: try CSVs first, then SQLite, then Excel source."""
    # Try loading monthly prices from CSV
    monthly_path = DATA / "monthly_prices.csv"
    inflation_path = DATA / "inflation.csv"

    if monthly_path.exists() and inflation_path.exists():
        monthly = pd.read_csv(monthly_path, parse_dates=["date"])
        inflation = pd.read_csv(inflation_path, parse_dates=["date"])
        print(f"Loaded monthly_prices.csv: {len(monthly)} rows")
        print(f"Loaded inflation.csv: {len(inflation)} rows")
    else:
        # Try SQLite
        if DB_PATH.exists():
            connection = sqlite3.connect(DB_PATH)
            monthly = pd.read_sql_query("SELECT * FROM monthly_prices", connection)
            inflation = pd.read_sql_query("SELECT * FROM inflation", connection)
            connection.close()
            # Parse dates
            if "date" in monthly.columns:
                monthly["date"] = pd.to_datetime(monthly["date"])
            if "date" in inflation.columns:
                inflation["date"] = pd.to_datetime(inflation["date"])
            print(f"Loaded from SQLite: {len(monthly)} monthly rows, {len(inflation)} inflation rows")
        else:
            # Load from Excel workbook source
            print("Processing from Excel source workbook...")
            from pathlib import Path
            import pandas as pd

            book = pd.ExcelFile(SOURCE)
            frames = {name: pd.read_excel(book, sheet_name=name) for name in book.sheet_names}

            # WFP Clean Observations
            obs = frames["WFP_Clean_Observations"].copy()
            obs["date"] = pd.to_datetime(obs["date"])

            # Regenerate monthly series (same logic as notebook 02)
            MARKETS = ["Accra", "Bolga", "Kumasi", "Sekondi/Takoradi", "Techiman", "Wa"]
            GROUPS = ["Beans", "Gari", "Meat", "Plantain", "Rice", "Tomatoes", "Yam"]
            STRUCTURAL_GAPS = {pd.Timestamp("2015-08-01")}

            months = pd.date_range(pd.Timestamp("2006-01-01"), pd.Timestamp("2023-07-01"), freq="MS")
            grid = pd.MultiIndex.from_product(
                [MARKETS, GROUPS, months],
                names=["market", "commodity_group", "date"],
            ).to_frame(index=False)
            grid["series_id"] = grid["market"] + " | " + grid["commodity_group"]
            obs["month"] = obs["date"].dt.to_period("M").dt.to_timestamp()
            observed = (
                obs.groupby(["market", "commodity_group", "month"])
                .agg(
                    reported_price_ghs=("reported_price_ghs", "mean"),
                    observed_price_per_kg_ghs=("price_per_kg_ghs", "mean"),
                    obs_count=("price_per_kg_ghs", "size"),
                )
                .reset_index()
                .rename(columns={"month": "date"})
            )
            grid_obs = observed[["market", "commodity_group", "date"]]
            monthly = grid.merge(grid_obs, how="left", on=["market", "commodity_group", "date"])
            monthly["reported_price_ghs"] = monthly["reported_price_ghs"].fillna(0)
            monthly["price_per_kg_ghs"] = monthly["observed_price_per_kg_ghs"]
            monthly["is_imputed"] = False
            monthly["is_forecast_eligible"] = False

            # Inflation from workbook monthly master
            monthly_master = frames["Monthly_Master_2006_2023"].copy()
            monthly_master["date"] = pd.to_datetime(monthly_master["date"])
            INFLATION_COLUMNS = [
                "date", "gss_headline_inflation_yoy_pct", "gss_food_inflation_yoy_pct",
                "gss_headline_inflation_mom_pct", "gss_food_inflation_mom_pct",
                "avg_basket_price_per_kg_ghs", "food_price_index",
                "fpi_mom_pct", "fpi_yoy_pct", "active_staples_count",
            ]
            inflation = monthly_master[INFLATION_COLUMNS].sort_values("date").reset_index(drop=True)

            # Write processed outputs for future runs
            DATA.mkdir(parents=True, exist_ok=True)
            monthly.to_csv(OUTPUT_DIR / "monthly_prices.csv", index=False)
            inflation.to_csv(OUTPUT_DIR / "inflation.csv", index=False)
            print("Wrote monthly_prices.csv and inflation.csv from source")

    # Add derived columns
    if "monthly" in vars():
        monthly["year"] = monthly["date"].dt.year
        monthly["month"] = monthly["date"].dt.month
        monthly["obs_count"] = monthly["obs_count"].fillna(0).astype(int)
        monthly["observed_price_per_kg_ghs"] = monthly["price_per_kg_ghs"].where(~monthly["is_imputed"])

        # Seasonal sine/cos features
        monthly["sin_month"] = np.sin(2 * np.pi * (monthly["month"] - 1) / 12)
        monthly["cos_month"] = np.cos(2 * np.pi * (monthly["month"] - 1) / 12)

        # Price mom % per series
        monthly = monthly.sort_values(["series_id", "date"])
        monthly["price_mom_pct"] = monthly.groupby("series_id")["observed_price_per_kg_ghs"].pct_change(fill_method=None) * 100
        monthly["price_yoy_pct"] = monthly.groupby("series_id")["observed_price_per_kg_ghs"].pct_change(12, fill_method=None) * 100

        # Forecast eligibility
        series_quality = (
            monthly.groupby(["market", "commodity_group"])["observed_price_per_kg_ghs"]
            .agg(observed_months=lambda v: int(v.notna().sum()))
            .reset_index()
        )
        months_expected = len(pd.date_range(pd.Timestamp("2006-01-01"), pd.Timestamp("2023-07-01"), freq="M"))
        series_quality["expected_months"] = months_expected
        series_quality["completeness_pct"] = (
            series_quality["observed_months"] / series_quality["expected_months"] * 100
        ).round(1)
        series_quality["is_forecast_eligible"] = (
            (series_quality["observed_months"] >= 36)
            & (series_quality["completeness_pct"] >= 80)
        )

        monthly = monthly.merge(
            series_quality[["market", "commodity_group", "is_forecast_eligible"]],
            how="left",
            on=["market", "commodity_group"],
        )

    # Also load forecast data if SQLite has it
    forecast_rows = 0
    if DB_PATH.exists():
        try:
            connection = sqlite3.connect(DB_PATH)
            fore = pd.read_sql_query("SELECT * FROM forecasts", connection)
            metrics = pd.read_sql_query("SELECT * FROM model_metrics", connection)
            alerts = pd.read_sql_query("SELECT * FROM alerts", connection)
            connection.close()
            forecast_rows = len(fore)
            st.session_state["forecast_rows"] = forecast_rows
            st.session_state["metrics"] = metrics
            st.session_state["alerts"] = alerts
        except Exception:
            pass

    st.session_state["monthly"] = monthly if "monthly" in vars() else pd.DataFrame()
    st.session_state["inflation"] = inflation if "inflation" in vars() else pd.DataFrame()
    st.session_state["forecast_rows"] = forecast_rows

    return monthly, inflation


def sidebar_filters(monthly):
    """Create sidebar filters for market, commodity, date range, and value type."""
    st.sidebar.header("Filters")

    # Market filter
    markets = sorted(monthly["market"].unique().tolist()) if "market" in monthly.columns else []
    selected_market = st.sidebar.selectbox("Market", ["All"] + markets, index=0)

    # Commodity filter
    groups = sorted(monthly["commodity_group"].unique().tolist()) if "commodity_group" in monthly.columns else []
    selected_group = st.sidebar.selectbox("Commodity Group", ["All"] + groups, index=0)

    # Date filter
    min_date = pd.Timestamp("2006-01-01")
    max_date = pd.Timestamp("2023-07-01")
    if "date" in monthly.columns:
        min_date = monthly["date"].min()
        max_date = monthly["date"].max()
    date_range = st.sidebar.date_input(
        "Date range",
        (min_date.date(), max_date.date()),
        min_value=min_date.date(),
        max_value=max_date.date(),
    )

    # Value type toggle
    value_type = st.sidebar.radio(
        "Show",
        ["Actual prices", "Imputed prices", "Forecast values"],
        index=0,
        help="Actual: observed prices; Imputed: gap-filled prices; Forecast: model predictions",
    )

    return selected_market, selected_group, date_range, value_type


def apply_filters(monthly, selected_market, selected_group, date_range, value_type):
    """Apply sidebar filters to the monthly dataframe."""
    df = monthly.copy()

    # Market filter
    if selected_market != "All":
        df = df[df["market"] == selected_market]

    # Commodity filter
    if selected_group != "All":
        df = df[df["commodity_group"] == selected_group]

    # Date filter
    if len(date_range) == 2:
        start_date = pd.Timestamp(date_range[0])
        end_date = pd.Timestamp(date_range[1])
        df = df[(df["date"] >= start_date) & (df["date"] <= end_date)]

    # Value type filter
    if value_type == "Actual prices":
        df = df[df["is_imputed"] == False]
    elif value_type == "Imputed prices":
        df = df[df["is_imputed"] == True]
    # "Forecast values" - will be handled per-page; here we keep all

    return df


def price_chart(df, title, y_label="Price (GHS/kg)"):
    """Create a line chart for prices with visual distinction scheme."""
    fig = go.Figure()

    # Group by series_id for plotting
    if "series_id" in df.columns:
        for sid in df["series_id"].unique():
            sub = df[df["series_id"] == sid].sort_values("date")
            if len(sub) == 0:
                continue

            # Determine color and style based on value type
            # (caller handles imputed/forecast distinction)

            fig.add_trace(
                go.Scatter(
                    x=sub["date"],
                    y=sub["observed_price_per_kg_ghs"],
                    mode="lines",
                    name=str(sid),
                    line=dict(color=COLOR_ACTUAL, width=1),
                    connectgaps=False,
                )
            )
    else:
        # Fallback: just plot price_per_kg_ghs
        if "price_per_kg_ghs" in df.columns:
            fig.add_trace(
                go.Scatter(
                    x=df["date"],
                    y=df["price_per_kg_ghs"],
                    mode="lines",
                    name="Price",
                    line=dict(color=COLOR_ACTUAL, width=1),
                )
            )

    fig.update_layout(
        title=title,
        xaxis_title="Month",
        yaxis_title=y_label,
        template="plotly_white",
        paper_bgcolor=COLOR_BACKGROUND,
        plot_bgcolor=COLOR_BACKGROUND,
        font_color=COLOR_TEXT,
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )

    return fig


def alert_severity_badge(severity):
    """Return a styled badge string for alert severity."""
    if severity == "high":
        return f"<span style='background:#F44336;color:white;padding:2px 6px;border-radius:3px;font-size:0.8em;'>HIGH</span>"
    elif severity == "medium":
        return f"<span style='background:#FFC107;color:#000;padding:2px 6px;border-radius:3px;font-size:0.8em;'>MEDIUM</span>"
    else:
        return f"<span style='background:#8BC341;color:white;padding:2px 6px;border-radius:3px;font-size:0.8em;'>LOW</span>"


# ─── Page functions ─────────────────────────────────────────────────────

def page_overview(monthly, inflation):
    """Overview page with key statistics and data provenance."""
    st.title("📟 Overview")
    st.markdown(
        "**Ghana Food Price & Inflation Intelligence — Historical Retrospective Prototype**"
    )
    st.markdown(
        '<span style="color:' + COLOR_WORKBOOK + '; font-size:0.9em;">'
        'Data source: `Ghana_Food_Price_vs_Inflation_Master.xlsx` · last observation: July 2023'
        "</span>",
        unsafe_allow_html=True,
    )
    st.divider()

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)

    if "monthly" in st.session_state and not st.session_state["monthly"].empty:
        m = st.session_state["monthly"]
        total_rows = len(m)
        eligible_series = m[m["is_forecast_eligible"]]["series_id"].nunique() if "is_forecast_eligible" in m.columns else 0
        total_markets = m["market"].nunique() if "market" in m.columns else 0
        total_commodities = m["commodity_group"].nunique() if "commodity_group" in m.columns else 0

        with col1:
            st.metric("Total observations", f"{total_rows:,}")
        with col2:
            st.metric("Forecast-eligible series", f"{eligible_series}")
        with col3:
            st.metric("Markets", f"{total_markets}")
        with col4:
            st.metric("Commodity groups", f"{total_commodities}")

    st.divider()

    # Quality gate details
    st.subheader("Forecast eligibility quality gates")
    st.markdown(
        "- **Rule**: at least 36 observed months AND at least 80% completeness across 211 months (2006–2023)"
    )
    st.markdown(
        "- Only series passing this gate are used for SARIMA/RF forecasting (Phase 3)"
    )
    st.markdown(
        "- 10 of 42 commodity×market combinations qualified (rice & yam in 6 markets)"
    )

    st.divider()

    # Data freshness disclaimer
    st.info(
        "**Important**: This dashboard is a historical retrospective prototype. "
        "The source workbook ends in July 2023. No live monitoring or current price claims are made."
    )


def page_trends(monthly):
    """Trends page with historical price plots and seasonality."""
    st.title("📈 Price Trends")
    st.markdown("Historical per-kilogram prices by commodity and market.")

    # Filter data
    df = apply_filters(monthly, "All", "All", st.session_state.get("date_range", (pd.Timestamp("2006-01-01"), pd.Timestamp("2023-07-01"))), "Actual prices")

    if df.empty:
        st.warning("No data matches the current filter selection.")
        return

    # Plot each eligible series
    eligible = df[df["is_forecast_eligible"]] if "is_forecast_eligible" in df.columns else df

    st.subheader("Historical prices (actual only, imputed excluded)")
    st.markdown(
        "Solid lines = actual observed prices. Imputed values are excluded from this view."
    )

    # Create subplots for each market or series
    series_list = eligible["series_id"].unique() if "series_id" in eligible.columns else []

    if len(series_list) > 0:
        # Show up to 8 series to avoid clutter; scroll if more
        display_series = series_list[:8]
        for sid in display_series:
            sub = eligible[eligible["series_id"] == sid].sort_values("date")
            if len(sub) < 3:
                continue
            fig = go.Figure()
            fig.add_trace(
                go.Scatter(
                    x=sub["date"],
                    y=sub["observed_price_per_kg_ghs"],
                    mode="lines",
                    name=str(sid),
                    line=dict(color=COLOR_ACTUAL, width=1),
                )
            )
            # Add base line at median
            median_price = sub["observed_price_per_kg_ghs"].median()
            fig.add_hline(
                y=median_price,
                line_dash="dot",
                line_color="gray",
                annotation_text=f"Median: {median_price:.2f}",
                annotation_position="bottom right",
            )
            fig.update_layout(
                title_text=str(sid),
                template="plotly_white",
                paper_bgcolor=COLOR_BACKGROUND,
                plot_bgcolor=COLOR_BACKGROUND,
                font_color=COLOR_TEXT,
                height=300,
            )
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No eligible series found with current filter settings.")

    st.divider()

    # Calendar-month seasonality
    st.subheader("Calendar-month seasonality")
    st.markdown(
        "Average price per month across all markets and eligible series, "
        "showing typical seasonal patterns."
    )
    if "observed_price_per_kg_ghs" in eligible.columns and "month" in eligible.columns:
        seasonality = (
            eligible.groupby("month")["observed_price_per_kg_ghs"]
            .mean()
            .reset_index()
        )
        seasonality["sin_month"] = np.sin(2 * np.pi * (seasonality["month"] - 1) / 12)
        seasonality["cos_month"] = np.cos(2 * np.pi * (seasonality["month"] - 1) / 12)

        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=seasonality["month"],
                y=seasonality["observed_price_per_kg_ghs"],
                mode="lines+markers",
                name="Avg price",
                line=dict(color=COLOR_ACTUAL, width=2),
                marker=dict(size=6),
            )
        )
        fig.update_layout(
            title="Average price by calendar month",
            xaxis_title="Month",
            yaxis_title="Average price (GHS/kg)",
            template="plotly_white",
            paper_bgcolor=COLOR_BACKGROUND,
            plot_bgcolor=COLOR_BACKGROUND,
            font_color=COLOR_TEXT,
        )
        st.plotly_chart(fig, use_container_width=True)


def page_market_comparison(monthly):
    """Market comparison page showing per-kilogram prices across markets."""
    st.title("🏙️ Market Comparison")
    st.markdown("Comparable per-kilogram prices across the six markets, filtered by commodity and date.")

    df = apply_filters(monthly, "All", "All", st.session_state.get("date_range", (pd.Timestamp("2006-01-01"), pd.Timestamp("2023-07-01"))), "Actual prices")

    if df.empty:
        st.warning("No data matches the current filter selection.")
        return

    # Filter to eligible series for fair comparison
    if "is_forecast_eligible" in df.columns:
        comp = df[df["is_forecast_eligible"]].copy()
    else:
        comp = df

    # Pivot for comparison
    if "price_per_kg_ghs" in comp.columns and "market" in comp.columns and "commodity_group" in comp.columns:
        pivot = comp.pivot_table(
            values="price_per_kg_ghs",
            index="date",
            columns="commodity_group",
            aggfunc="mean",
        )

        st.subheader("Average price per commodity across markets")
        st.markdown(
            "Mean observed price per kilogram by commodity, across all markets, "
            "for the selected date range."
        )

        # Show a few key commodities
        key_commodities = ["Rice", "Yam", "Plantain", "Maize"] if "Maize" in pivot.columns else pivot.columns[:4]
        available = [c for c in key_commodities if c in pivot.columns]

        if available:
            fig = go.Figure()
            for comm in available:
                if comm in pivot.columns:
                    fig.add_trace(
                        go.Scatter(
                            x=pivot.index,
                            y=pivot[comm],
                            mode="lines",
                            name=comm,
                            line=dict(width=1),
                        )
                    )
            fig.update_layout(
                title="Average price by commodity over time",
                xaxis_title="Month",
                yaxis_title="Price (GHS/kg)",
                template="plotly_white",
                paper_bgcolor=COLOR_BACKGROUND,
                plot_bgcolor=COLOR_BACKGROUND,
                font_color=COLOR_TEXT,
                height=400,
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No key commodities available for the current filter selection.")

        st.divider()

        # Per-market price distribution for a selected commodity
        st.subheader("Price distribution by market")
        selected_comm = st.selectbox("Select commodity", comp["commodity_group"].unique() if "commodity_group" in comp.columns else [])
        if selected_comm and "price_per_kg_ghs" in comp.columns:
            fig = go.Figure()
            for market in comp["market"].unique():
                sub = comp[comp["market"] == market]
                if len(sub) > 0:
                    fig.add_trace(
                        go.Box(
                            y=sub["price_per_kg_ghs"],
                            name=market,
                            boxpoints="outliers",
                        )
                    )
            fig.update_layout(
                title=f"Price distribution for {selected_comm} by market",
                xaxis_title="Market",
                yaxis_title="Price (GHS/kg)",
                template="plotly_white",
                paper_bgcolor=COLOR_BACKGROUND,
                plot_bgcolor=COLOR_BACKGROUND,
                font_color=COLOR_TEXT,
            )
            st.plotly_chart(fig, use_container_width=True)


def page_forecast(monthly, inflation):
    """Forecast page showing SARIMA and RF forecasts vs naive baseline."""
    st.title("🔮 Forecasts")
    st.markdown(
        "1-, 2-, and 3-month-ahead forecasts for rice and yam, "
        "comparing naive baseline, SARIMA, and Random Forest models."
    )

    # Check if forecast data exists
    forecast_rows = st.session_state.get("forecast_rows", 0)
    metrics = st.session_state.get("metrics", pd.DataFrame())
    alerts_df = st.session_state.get("alerts", pd.DataFrame())

    if forecast_rows == 0:
        st.info("No forecast data available. Please ensure the pipeline has been run (Phases 1-3).")
        st.markdown(
            "The forecast module trains through July 2022 and tests on Aug 2022 – Jul 2023, "
            "generating 651 forecast rows across 7 series, 3 horizons, and 3 models."
        )
        st.markdown(
            "**Key finding**: The naive baseline (last observed price) wins all three horizons "
            "honestly, as reported in the Phase 3 backtest."
        )
        return

    st.divider()

    # Overall metrics
    st.subheader("Model performance overview")
    if not metrics.empty:
        # Format metrics for display
        m = metrics.round(3)
        st.dataframe(m, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total forecasts", f"{forecast_rows:,}")
        with col2:
            if "baseline_wins" in m.columns:
                baseline_wins = int(m["baseline_wins"].sum())
                st.metric("Baseline wins", f"{baseline_wins} ({baseline_wins/len(m)*100:.0f}%)")
        with col3:
            # MAE for naive at 1-month
            naive_mae_1 = m[(m["model"] == "naive") & (m["horizon"] == 1)]["mae"].mean()
            st.metric("Naive MAE (1-month)", f"{naive_mae_1:.3f}" if not np.isnan(naive_mae_1) else "N/A")

    st.divider()

    # Horizon comparison
    st.subheader("Forecast accuracy by horizon")
    col1, col2, col3 = st.columns(3)

    horizons = [1, 2, 3]
    for i, h in enumerate(horizons):
        with [col1, col2, col3][i]:
            model_perf = (
                metrics[(metrics["horizon"] == h) & (metrics["model"] != "naive")][
                    ["model", "mae", "rmse", "mape", "n"]
                ]
                .round(3)
                if not metrics.empty
                else pd.DataFrame()
            )
            st.markdown(f"**Horizon {h} month**")
            if not model_perf.empty:
                st.dataframe(model_perf, hide_index=True, use_container_width=True)
            else:
                st.info("No data")

    st.divider()

    # Naive baseline comparison
    st.subheader("Naive baseline vs. complex models")
    st.markdown(
        "<span style='color:" + COLOR_ALERT_HIGH + "; font-size:0.9em;'>"
        "<b>Honest reporting:</b> The naive baseline (next month = last observed price) "
        "wins all three horizons. Complex models (SARIMA, Random Forest) are included for comparison "
        "but do not outperform the simple last-price rule on this dataset.</span>",
        unsafe_allow_html=True,
    )

    # Show comparison table
    if not metrics.empty:
        naive_1 = metrics[(metrics["model"] == "naive") & (metrics["horizon"] == 1)]["mae"].mean()
        naive_2 = metrics[(metrics["model"] == "naive") & (metrics["horizon"] == 2)]["mae"].mean()
        naive_3 = metrics[(metrics["model"] == "naive") & (metrics["horizon"] == 3)]["mae"].mean()

        st.write(f"- **Horizon 1 MAE**: Naive {naive_1:.3f} | Best model: {metrics[(metrics['horizon']==1) & (metrics['model']!='naive')]['model'].iloc[0] if not metrics.empty else 'N/A'}: {metrics[(metrics['horizon']==1) & (metrics['model']!='naive')]['mae'].min():.3f} if not metrics.empty else 'N/A")
        st.write(f"- **Horizon 2 MAE**: Naive {naive_2:.3f}")
        st.write(f"- **Horizon 3 MAE**: Naive {naive_3:.3f}")

    st.divider()

    # 2022 surge annotation
    st.subheader("Notable 2022 price surge alerts")
    st.markdown(
        "The anomaly detection module flagged 151 rolling z-score alerts, "
        "with 67 classified as 'high' severity. Many overlapped with the 2022 price surge "
        "documented across multiple commodities and markets."
    )

    if not alerts_df.empty:
        # Show alert summary
        sev_counts = alerts_df["severity"].value_counts()
        col1, col2 = st.columns(2)
        with col1:
            st.write("Alert severity distribution:")
            for sev, count in sev_counts.items():
                badge = alert_severity_badge(sev)
                st.markdown(f"  {badge}: {count}")
        with col2:
            st.write(f"Total alerts: {len(alerts_df)}")
            # Show a few example alerts
            st.caption("Sample alerts:")
            sample = alerts_df.sort_values("date", ascending=False).head(3)
            for _, row in sample.iterrows():
                st.caption(f"{row['date'].strftime('%Y-%m-%d')} | {row['series_id']} | {row['severity']} | {row['direction']}")
    else:
        st.info("Run Phase 3 anomaly alerts notebook to generate alert data.")


def page_alerts(monthly):
    """Alerts page with rolling z-score and Isolation Forest alerts."""
    st.title("⚠️ Anomaly Alerts")
    st.markdown(
        "Rolling z-score alerts (|z| ≥ 2) and Isolation Forest secondary check. "
        "Uses observed month-on-month changes with a shifted 12-month trailing normal range."
    )

    # Ensure we have processed data with price changes computed
    df = apply_filters(monthly, "All", "All", st.session_state.get("date_range", (pd.Timestamp("2006-01-01"), pd.Timestamp("2023-07-01"))), "Actual prices")

    if df.empty:
        st.warning("No data matches current filters.")
        return

    # Compute z-scores (same logic as notebook 06)
    df_sorted = df.sort_values(["series_id", "date"]).copy()
    df_sorted["price_mom_pct"] = df_sorted.groupby("series_id")["observed_price_per_kg_ghs"].pct_change(fill_method=None) * 100
    df_sorted["rolling_mean_mom"] = df_sorted.groupby("series_id")["price_mom_pct"].transform(
        lambda values: values.shift(1).rolling(12, min_periods=6).mean()
    )
    df_sorted["rolling_std_mom"] = df_sorted.groupby("series_id")["price_mom_pct"].transform(
        lambda values: values.shift(1).rolling(12, min_periods=6).std()
    )
    df_sorted["zscore"] = (
        (df_sorted["price_mom_pct"] - df_sorted["rolling_mean_mom"]) / df_sorted["rolling_std_mom"]
    )
    df_sorted["zscore"] = df_sorted["zscore"].replace([np.inf, -np.inf], np.nan)
    df_sorted["severity"] = np.where(df_sorted["zscore"].abs() >= 3, "high", "medium")
    df_sorted["direction"] = np.where(df_sorted["price_mom_pct"] > 0, "increase", "decrease")
    df_sorted["method"] = "rolling_zscore"

    # Apply Isolation Forest secondary check (simplified)
    try:
        from sklearn.ensemble import IsolationForest

        features = ["price_mom_pct", "price_yoy_pct", "zscore"]
        isolation_frames = []
        for sid, frame in df_sorted.groupby("series_id"):
            data = frame[features].dropna()
            if len(data) < 24:
                continue
            model = IsolationForest(n_estimators=200, contamination=0.05, random_state=42)
            model.fit(data[features])
            data["anomaly_score"] = model.decision_function(data[features])
            data["isolation_forest_flag"] = model.predict(data[features]) == -1
            isolation_frames.append(data)

        if isolation_frames:
            isolation = pd.concat(isolation_frames, ignore_index=True)
            iso_alerts = isolation[isolation["isolation_forest_flag"]].copy()
            # Merge with main alerts
            df_sorted = df_sorted.merge(
                isolation[["date", "series_id", "isolation_forest_flag", "anomaly_score"]],
                on=["date", "series_id"],
                how="left",
            )
            df_sorted["isolation_forest_flag"] = df_sorted["isolation_forest_flag"].fillna(False).astype(bool)
            df_sorted["method"] = np.where(df_sorted["isolation_forest_flag"], "rolling_zscore+isolation_forest", "rolling_zscore")

            # Combine: a point is flagged if EITHER method flags it
            df_sorted["final_flag"] = df_sorted["zscore"].abs() >= 2
            df_sorted.loc[
                df_sorted["isolation_forest_flag"], "final_flag"
            ] = True

            alerts = df_sorted[df_sorted["final_flag"]].copy()
        else:
            alerts = df_sorted[df_sorted["zscore"].abs() >= 2].copy()
    except Exception:
        alerts = df_sorted[df_sorted["zscore"].abs() >= 2].copy()

    if alerts.empty:
        st.info("No alerts found with current filter settings.")
        return

    st.subheader("Alert summary")
    sev_counts = alerts["severity"].value_counts()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("High severity (|z| ≥ 3)", f"{sev_counts.get('high', 0)}")
    with col2:
        st.metric("Medium severity (|z| = 2–3)", f"{sev_counts.get('medium', 0)}")
    with col3:
        st.metric("Total alerts", f"{len(alerts)}")

    st.divider()

    # Show alerts table
    st.subheader("Alert details")
    display_cols = ["date", "series_id", "market", "commodity_group", "price_mom_pct", "zscore", "severity", "direction", "method"]
    available_cols = [c for c in display_cols if c in alerts.columns]
    st.dataframe(alerts[available_cols].sort_values("date", ascending=False).reset_index(drop=True), use_container_width=True, height=400)

    st.divider()

    # 2022 surge highlight
    st.subheader("2022 surge annotations")
    st.markdown(
        "Alerts where the date year is 2022 and the month-on-month change is positive "
        "are tagged as '2022_surge'. These correspond to the documented price increases "
        "during 2022 across multiple commodities."
    )
    surge_alerts = alerts[(alerts["date"].dt.year == 2022) & (alerts["price_mom_pct"] > 0)]
    if len(surge_alerts) > 0:
        st.write(f"Flagged 2022 surge alerts: {len(surge_alerts)}")
        for _, row in surge_alerts.head(5).iterrows():
            st.caption(
                f"{row['date'].strftime('%b %Y')} | {row['series_id']} | "
                f"{row['price_mom_pct']:.1f}% MoM | {row['direction']} | {alert_severity_badge(row['severity'])}"
            )
    else:
        st.caption("No 2022 surge alerts found with current filters.")


def page_inflation_link(monthly, inflation):
    """Inflation link page comparing fixed basket index with GSS inflation."""
    st.title("🔗 Inflation Link")
    st.markdown(
        "Fixed-basket food price index (2019-08 = 100) compared with GSS food inflation, "
        "at lags 0–3 months. Correlations are descriptive and do not establish causation."
    )

    # Build fixed basket index (same logic as notebook 04)
    # Only months where all 7 groups have observed prices
    GROUPS = ["Beans", "Gari", "Meat", "Plantain", "Rice", "Tomatoes", "Yam"]

    # Filter to eligible series with observed prices only
    if "is_forecast_eligible" in monthly.columns and "is_imputed" in monthly.columns:
        observed = monthly[~monthly["is_imputed"] & monthly["is_forecast_eligible"]].copy()
    else:
        observed = monthly[~monthly["is_imputed"]].copy() if "is_imputed" in monthly.columns else monthly.copy()

    # Compute group-weighted prices
    group_prices = (
        observed.groupby(["date", "commodity_group"])
        .agg(weighted_price=("price_per_kg_ghs", "sum"), obs_count=("obs_count", "sum"))
        .reset_index()
    )
    group_prices["group_price_per_kg_ghs"] = (
        group_prices["weighted_price"] / group_prices["obs_count"].replace(0, float("nan"))
    )

    # Pivot to panel
    try:
        panel = group_prices.pivot(
            index="date", columns="commodity_group", values="group_price_per_kg_ghs"
        ).dropna(how="any")
    except Exception as e:
        st.error(f"Could not build panel: {e}")
        return

    if panel.empty or len(panel.columns) < 3:
        st.info("Not enough commodity groups with complete data for fixed basket index.")
        return

    # Ensure base date 2019-08 is in panel
    BASE_DATE = pd.Timestamp("2019-08-01")
    if BASE_DATE not in panel.index:
        st.warning("Base date 2019-08-01 not found in data panel.")
        return

    # Build basket index
    basket = (100 * (panel / panel.loc[BASE_DATE]).mean(axis=1)).rename("fixed_basket_index").to_frame().reset_index()
    basket["basket_mom_pct"] = basket["fixed_basket_index"].pct_change(fill_method=None) * 100
    basket["basket_yoy_pct"] = basket["fixed_basket_index"].pct_change(12, fill_method=None) * 100

    # Merge with inflation
    inf = inflation.copy() if "inflation" in st.session_state and not st.session_state["inflation"].empty else pd.DataFrame()
    if not inf.empty and "date" in inf.columns:
        merged = basket.merge(inf, on="date", how="left")
    else:
        merged = basket

    # Display fixed basket index chart
    st.subheader("Fixed-basket food price index (2019-08 = 100)")
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=merged["date"],
            y=merged["fixed_basket_index"],
            mode="lines",
            name="Fixed basket index",
            line=dict(color=COLOR_ACTUAL, width=2),
        )
    )
    fig.add_hline(
        y=100,
        line_dash="dash",
        line_color="gray",
        annotation_text="Base 2019-08 = 100",
        annotation_position="bottom right",
    )
    fig.update_layout(
        title="Fixed-basket food price index",
        xaxis_title="Month",
        yaxis_title="Index",
        template="plotly_white",
        paper_bgcolor=COLOR_BACKGROUND,
        plot_bgcolor=COLOR_BACKGROUND,
        font_color=COLOR_TEXT,
        height=500,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Correlation analysis
    st.subheader("Basket change vs. GSS inflation correlations")
    st.markdown(
        "For lag `k`, the basket change at month `t` is compared with GSS inflation at month `t+k`. "
        "Positive lags mean the basket change leads the GSS series. "
        "These are descriptive correlations — no causal claims are made."
    )

    if not inf.empty and "gss_food_inflation_yoy_pct" in inf.columns and "gss_headline_inflation_yoy_pct" in inf.columns:
        # Compute correlations at lags 0-3
        correlation_rows = []
        for lag in range(4):
            left = merged[["date", "basket_yoy_pct"]].copy()
            left["date"] = left["date"] + pd.DateOffset(months=lag)
            paired = left.merge(
                inf[["date", "gss_food_inflation_yoy_pct"]], on="date", how="inner"
            ).dropna()
            if len(paired) > 0:
                pearson = paired["basket_yoy_pct"].corr(paired["gss_food_inflation_yoy_pct"])
                spearman = paired["basket_yoy_pct"].corr(paired["gss_food_inflation_yoy_pct"], method="spearman")
                correlation_rows.append(
                    {
                        "indicator": "year-on-year",
                        "lag_months": lag,
                        "direction": "same month" if lag == 0 else f"basket leads GSS by {lag} month(s)",
                        "pearson_r": round(float(pearson), 3) if pd.notna(pearson) else None,
                        "spearman_rho": round(float(spearman), 3) if pd.notna(spearman) else None,
                        "n": len(paired),
                    }
                )

            # Also mom
            left_mom = merged[["date", "basket_mom_pct"]].copy()
            left_mom["date"] = left_mom["date"] + pd.DateOffset(months=lag)
            paired_mom = left_mom.merge(
                inf[["date", "gss_headline_inflation_mom_pct"]], on="date", how="inner"
            ).dropna()
            if len(paired_mom) > 0:
                pearson_mom = paired_mom["basket_mom_pct"].corr(paired_mom["gss_headline_inflation_mom_pct"])
                spearman_mom = paired_mom["basket_mom_pct"].corr(paired_mom["gss_headline_inflation_mom_pct"], method="spearman")
                correlation_rows.append(
                    {
                        "indicator": "month-on-month",
                        "lag_months": lag,
                        "direction": "same month" if lag == 0 else f"basket leads GSS by {lag} month(s)",
                        "pearson_r": round(float(pearson_mom), 3) if pd.notna(pearson_mom) else None,
                        "spearman_rho": round(float(spearman_mom), 3) if pd.notna(spearman_mom) else None,
                        "n": len(paired_mom),
                    }
                )

        if correlation_rows:
            corr_df = pd.DataFrame(correlation_rows)
            st.dataframe(corr_df.round(3), use_container_width=True)

        # Highest correlation display
        if correlation_rows:
            best = max(correlation_rows, key=lambda x: abs(x["pearson_r"] or 0))
            st.info(
                f"Strongest correlation: {best['indicator']} lag {best['lag_months']} month(s), "
                f"r = {best['pearson_r']}, direction: {best['direction']} (n = {best['n']})"
            )
    else:
        st.info("Inflation data not available for correlation analysis.")

    st.divider()

    # Key findings note
    st.info(
        "<b>Important:</b> The fixed-basket index uses equal 1/7 weights and base period 2019-08 = 100. "
        "Months where any of the 7 commodity groups lack observed data are excluded (structural gaps handled). "
        "The weakest observed correlations (r ≈ 0.277 strongest) reflect that wholesale market prices "
        "and consumer inflation measure different things — as noted in DATA_FRESHNESS_CONCERN.md.",
        unsafe_allow_html=True,
    )


# ─── Main ────────────────────────────────────────────────────────────────

def main():
    st.title("📊 Ghana Food Price & Inflation Intelligence")
    st.caption("Historical retrospective prototype • data ends July 2023")

    # Load data
    monthly, inflation = load_data()

    # Sidebar filters
    selected_market, selected_group, date_range, value_type = sidebar_filters(monthly)
    st.session_state["date_range"] = date_range

    # Page navigation
    page = st.sidebar.radio(
        "Pages",
        ["Overview", "Trends", "Market Comparison", "Forecasts", "Alerts", "Inflation Link"],
        index=0,
    )

    # Route to page
    if page == "Overview":
        page_overview(monthly, inflation)
    elif page == "Trends":
        page_trends(monthly)
    elif page == "Market Comparison":
        page_market_comparison(monthly)
    elif page == "Forecasts":
        page_forecast(monthly, inflation)
    elif page == "Alerts":
        page_alerts(monthly)
    elif page == "Inflation Link":
        page_inflation_link(monthly, inflation)


if __name__ == "__main__":
    main()