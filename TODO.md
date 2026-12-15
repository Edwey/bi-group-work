# TODO — Ghana Food Price & Inflation Intelligence System

Scope: six-week group project using `Ghana_Food_Price_vs_Inflation_Master.xlsx` as the Version 1 source. See `DATA_FRESHNESS_CONCERN.md`.

## Phase 0 — Foundation
- [x] Create public GitHub repo and push the workbook
- [x] Write the data-freshness concern note
- [x] Create this TODO and the PROGRESS handover file
- [x] Set up Python virtual environment (`.venv/`)
- [x] Create `requirements.txt` with pinned versions
- [x] Install pandas, NumPy, OpenPyXL, statsmodels, scikit-learn, Streamlit, Plotly, pytest, JupyterLab and ipykernel
- [x] Add `.gitignore` for `.venv/`, caches and generated outputs
- [ ] Confirm the six markets, seven commodities and retrospective framing with the group
- [x] Create Jupyter notebooks for each phase when the code is reintroduced

## Phase 1 — Data audit and cleaning (Week 1)
- [x] Open the workbook and list every sheet, column and row count
- [x] Check date range, missing prices, duplicates and inconsistent commodity names
- [x] Identify units (kg/tuber/bunch) and actual/aggregate flags; no wholesale/retail column exists
- [x] Standardise comparable units; keep original values and document conversion factors
- [x] Apply quality gates: at least 36 observed months and 80% completeness before filling gaps
- [x] Record structural gaps; do not impute them
- [x] Build the cleaning pipeline that regenerates monthly series from the observation sheet
- [x] Fill only gaps of at most two months; flag imputed values; keep real price spikes
- [x] Export `clean_prices.csv`, `monthly_prices.csv`, `inflation.csv`
- [x] Export `data_quality_report.csv` and `data_dictionary.md`
- [x] Create `prices.sqlite` with monthly_prices, inflation, forecasts, alerts, model_metrics and data_sources
- [x] Add notebook validation cells for cleaning outputs

## Phase 2 — BI and inflation link (Week 2)
- [x] Plot historical prices by commodity and market
- [x] Compare markets only on the same commodity, per-kg unit and month; note that no price-type column exists
- [x] Calculate seasonality by calendar month
- [x] Calculate month-on-month and year-on-year percentage changes
- [x] Build a fixed-basket price index with a stated base period and weights
- [x] Verify workbook inflation figures against official GSS records (`.verification/data/reference/gss_inflation.csv`)
- [x] Compare index changes with GSS food inflation on matching dates
- [x] Calculate correlations at lags 0, 1, 2 and 3 months with sample sizes
- [x] Write a short findings report; weak relationships are acceptable findings
- [x] Add notebook validation cells for analysis outputs

## Phase 3 — Forecasting and early warnings (Weeks 3–4)
- [x] Start with rice and yam; expand only if the pipeline works
- [x] Build the naïve baseline (next month = last observed price)
- [x] Train SARIMA as the main model and Random Forest as comparison
- [x] Train through Jul 2022; test on Aug 2022 – Jul 2023
- [x] Use earlier rolling validation for tuning; never use future information
- [x] Generate 1-, 2- and 3-month forecasts; never score against imputed targets
- [x] Report MAE, RMSE and MAPE for all models including the baseline
- [x] Record model failures and whether the baseline wins
- [x] Calculate rolling z-scores of monthly changes (thresholds 2 and 3)
- [x] Train Isolation Forest as a second anomaly check
- [x] Review alerts against the 2022 surge and other documented spikes
- [x] Save alerts with date, market, commodity, change, severity, method and explanation
- [x] Add notebook validation cells for forecast and alert outputs

## Phase 4 — Dashboard (Weeks 4–5)
- [x] Create the Streamlit app connected to SQLite (`.verification/app/streamlit_app.py`; the root `app.py` was removed — it was broken)
- [x] Build the six pages: Overview, Trends, Market comparison, Forecast, Alerts, Inflation link
- [x] Add market, commodity and date filters with clear units and labels
- [x] Show the last observation date (July 2023)
- [ ] Distinguish actual, interpolated and forecast values visually
- [x] Add downloadable results
- [x] Add model performance and data quality sections (`.verification/app/streamlit_app.py`)
- [ ] Test on desktop and mobile; keep training separate from app interactions

## Phase 5 — Test and deliver (Week 6)
- [ ] Test cleaning, conversions, missing data, database records, forecasts and alert rules
- [ ] Run the full pipeline from a clean computer using the installation instructions
- [ ] Ask another person to use the dashboard and record issues
- [ ] Fix defects and save evidence of test results
- [ ] Prepare the academic report, source register, model evaluation report, user guide and slides
- [ ] State limitations: data age, incomplete series, uncertain conversions, wholesale vs consumer prices, forecast error
- [ ] Practise the demo and defence answers

## Phase 6 — Dashboard v2 (stretch / post-submission)
- [ ] Visualize model training: show the train/validation/test split, SARIMA diagnostics and residual plots, Random Forest feature importance, per-horizon learning curves
- [ ] Add an in-dashboard "Train model" action: pick a series, run training from the UI, show progress, write results to SQLite (keep heavy training out of page load)
- [ ] Build a custom HTML/JS dashboard (decision made: replace Streamlit for v2). Python stays the engine — export charts/data as JSON/CSV from the pipeline and serve static files; use FastAPI/Flask only if live training or fresh data is needed
- [ ] Personalized look: custom CSS theme, branded layout, or a presentation-mode page tuned for screen-sharing
- [ ] Test the dashboard on desktop and mobile browsers

## Rules
- Update `PROGRESS.md` after every work session, even if only one item changed.
- Check an item off only when the artifact actually exists.
- If you stop mid-task, write the exact next command or action in `PROGRESS.md`.
- Keep the source workbook untouched.
