# SUGGESTIONS — Future Improvements

Ideas for Version 2 and beyond, beyond the current retrospective prototype.

## 1. Live / online data ingestion

The current system is frozen at July 2023 because it only reads the workbook.
To make it "current", add a data-ingestion step that pulls newer observations:

- **WFP food prices**: the Aug-2015 supplement already comes from the
  `electricsheepafrica/africa-wfp-food-prices-for-ghana` Hugging Face dataset —
  the same source likely has later months. Add a scheduled fetch (weekly/monthly)
  that appends to `clean_prices` and reruns `run_pipeline.py`.
- **GSS inflation**: scrape or download the latest CPI bulletins from
  statsghana.gov.gh (the reference CSV already records exact source URLs and
  table numbers — extend `gss_inflation.csv` the same way).
- Then forecasts become genuine nowcasts instead of backtests, and alerts become
  real early warnings.

## 2. Stronger AI / ML models

- **Spike classification**: instead of (or alongside) price-level regression,
  predict "will month-on-month change exceed ±10%?" — classification is often
  more robust on noisy economic series.
- **Market clustering**: KMeans on price-change correlation to group markets
  with similar behavior (e.g., do northern markets move together?).
- **More regressors**: XGBoost/LightGBM, Prophet, or a simple LSTM — compare
  against the naive/SARIMA/RF baseline already in place.
- **Feature engineering**: add GSS inflation, rainfall proxies, or fuel prices
  as exogenous inputs to SARIMA (`exog=`) and the Random Forest.
- **Ensemble**: average SARIMA + RF predictions; often beats either alone.

## 3. Dashboard improvements

- Map view of Ghana markets (Plotly scatter_geo).
- "What-if" shock calculator: user picks a commodity + % increase, see the
  basket-index and forecast impact.
- Alert subscription/export (email or CSV schedule).
- Dark mode toggle; mobile layout pass (currently untested on phones).

## 4. Methodology upgrades

- Walk-forward backtesting across multiple cutoff dates, not just one 80/20 split.
- Prediction intervals displayed on the Forecast page (SARIMA already produces
  them — `lower_bound`/`upper_bound` are saved but only shown as error bars).
- Diebold–Mariano test to check whether model differences are statistically
  significant, not just lower MAE.

## 5. Reporting / academic

- Reconcile the two pipelines' numbers for the report (see PROGRESS.md —
  notebooks vs `.verification/` give different series counts and splits).
- Source register is partially built (`data/reference/*.csv` has URLs);
  extend to every figure in the report.
