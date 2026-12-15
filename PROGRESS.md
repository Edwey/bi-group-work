# PROGRESS — Handover Log

Purpose: anyone can read this file, see exactly where the project stopped, and continue without asking questions.

Last updated: 2026-12-06 (pipeline verified end-to-end)

## Current status

- Phase: **Phase 4 — Dashboard built (two pipelines coexist; see "Pipeline layout" below)**
- Overall: notebook pipeline covers Phases 0–3; `.verification/` pipeline rebuilds the data with external WFP/GSS sources and includes a tested Streamlit dashboard
- Next person should start with: **Phase 5, first checkbox in `TODO.md`** (testing and delivery)
- Deferred by V1 scope: none — `.verification/` now verifies workbook inflation against official GSS reference values

## Pipeline layout

- `notebooks/` — the taught notebook pipeline (Phases 1–3). Canonical for the academic report narrative. Gap imputation was
  fixed on 2026-12-06: the 45 flagged rows now contain linear interpolations (previously they were written as NaN).
- `.verification/` — script pipeline (`run_pipeline.py` + `scripts/`) that rebuilds `data/processed` and `prices.sqlite`
  with the Aug-2015 WFP supplement and official GSS reference checks, then trains forecasts and alerts. Dashboard:
  `.verification/app/streamlit_app.py` (`streamlit run .verification/app/streamlit_app.py`). Its outputs are gitignored;
  regenerate with `.verification/run_pipeline.py`, `scripts/historical_analysis.py`, `scripts/train_forecasts.py`,
  `scripts/build_alerts.py`. Tests: `pytest .verification/tests`.
- The two pipelines produce different series counts and splits by design; use `.verification/` results for the dashboard
  and the notebooks for the report narrative. Do not mix their CSVs.

## Credits

- `.verification/` pipeline, dashboard and tests were contributed by **juju1240** on the `project-setup` branch —
  including the Aug-2015 WFP supplement, official GSS inflation verification, per-series forecast splits and the
  tested Streamlit app. Merged into `main` on 2026-12-06 after cleanup (broken `app.py` and committed artifacts removed).

## Decisions already made

- Use only `Ghana_Food_Price_vs_Inflation_Master.xlsx`; do not add external data in Version 1.
- Present the project as a **historical retrospective prototype**, not live monitoring.
- Forecasts are a backtest: train through Jul 2022, test on Aug 2022 – Jul 2023.
- Keep git history; generated outputs stay ignored or are recreated per phase.
- All code, reports and validation live in `.ipynb` notebooks under `notebooks/`; do not reintroduce standalone `.py` files in the workspace.
- Gap imputation is limited to forecast-eligible series; short interior gaps of at most two months are filled and flagged.
- The fixed basket uses observation-weighted commodity-group prices, equal `1/7` weights and `2019-08 = 100`; months without all seven groups are excluded.
- Forecast scope is the seven eligible rice/yam series; SARIMA order `(1, 1, 0)` was selected on Jan–Jun 2022 validation MAE (`0.284`).
- The naive baseline wins all three horizons; report that honestly rather than forcing a complex-model win.
- Anomaly alerts use a shifted 12-month rolling z-score (`|z| >= 2`, high at `|z| >= 3`) plus Isolation Forest as a second check.
- Keep a human-readable handover note in this file after every session.

## Completed

| Date | What | Where |
| --- | --- | --- |
| 2026-11-30 | Cleaned the code base; kept `.git`, `Ghana_Food_Intelligence_Project_Plan.docx` and `Ghana_Food_Price_vs_Inflation_Master.xlsx` | workspace root |
| 2026-11-30 | Recreated `.venv` and installed all Python dependencies | `.venv/` |
| 2026-11-30 | Recreated pinned dependency list | `requirements.txt` |
| 2026-11-30 | Recreated ignore rules for environment and generated files | `.gitignore` |
| 2026-11-30 | Rewrote the phase checklist and handover log | `TODO.md`, `PROGRESS.md` |
| 2026-11-30 | Rewrote the data-freshness concern note | `DATA_FRESHNESS_CONCERN.md` |
| 2026-11-30 | Verified package imports and dependency consistency | `.venv/`, `requirements.txt` |
| 2026-11-30 | Created and executed the workbook audit notebook | `notebooks/01_audit_workbook.ipynb`, `DATA_AUDIT.md` |
| 2026-11-30 | Created and executed the cleaning/database notebook | `notebooks/02_build_clean_data.ipynb`, `data/processed/`, `prices.sqlite` |
| 2026-11-30 | Verified Phase 1 row counts, imputation count, quality warning and SQLite tables | verification script outside workspace |
| 2026-11-30 | Created and executed the price trends and seasonality notebook | `notebooks/03_price_trends_and_seasonality.ipynb`, `outputs/analysis/` |
| 2026-11-30 | Created and executed the fixed basket and inflation link notebook | `notebooks/04_fixed_basket_and_inflation_link.ipynb`, `outputs/analysis/findings_report.md` |
| 2026-11-30 | Verified Phase 2 charts, CSVs, correlations and notebook execution | verification script outside workspace |
| 2026-11-30 | Created and executed the forecasting backtest notebook with validation tuning | `notebooks/05_forecasting_backtest.ipynb`, `outputs/forecasts/forecasts.csv`, `model_metrics.csv`, `validation_tuning.csv`, `forecast_summary.md` |
| 2026-11-30 | Created and executed the anomaly alert notebook with z-scores and Isolation Forest | `notebooks/06_anomaly_alerts.ipynb`, `outputs/forecasts/alerts.csv`, `isolation_forest_alerts.csv`, `alert_summary.md`, `alert_timeline.html` |
| 2026-11-30 | Verified Phase 3 counts, metrics, alerts, database tables and notebook execution | verification script outside workspace |

## Not yet committed/pushed

- `Ghana_Food_Intelligence_Project_Plan.docx`
- `DATA_FRESHNESS_CONCERN.md`
- `TODO.md`
- `PROGRESS.md`
- `requirements.txt`
- `.gitignore`
- `DATA_AUDIT.md`
- `notebooks/01_audit_workbook.ipynb`
- `notebooks/02_build_clean_data.ipynb`
- `notebooks/03_price_trends_and_seasonality.ipynb`
- `notebooks/04_fixed_basket_and_inflation_link.ipynb`
- `notebooks/05_forecasting_backtest.ipynb`
- `notebooks/06_anomaly_alerts.ipynb`

## Environment notes

- Python 3.11 virtual environment at `.venv/`.
- Dependencies are installed; `requirements.txt` is pinned from `pip freeze`.
- To work in notebooks: run `.venv\Scripts\jupyter lab` from this folder.
- To install from scratch: `.venv\Scripts\python.exe -m pip install -r requirements.txt`.
- To rerun and validate Phase 1:
  - `.venv\Scripts\jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks\01_audit_workbook.ipynb`
  - `.venv\Scripts\jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks\02_build_clean_data.ipynb`
- To rerun and validate Phase 2:
  - `.venv\Scripts\jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks\03_price_trends_and_seasonality.ipynb`
  - `.venv\Scripts\jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks\04_fixed_basket_and_inflation_link.ipynb`
- To rerun and validate Phase 3:
  - `.venv\Scripts\jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks\05_forecasting_backtest.ipynb`
  - `.venv\Scripts\jupyter.exe nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks\06_anomaly_alerts.ipynb`
- Validation is written as assertions inside notebooks; there is no standalone pytest suite.

## Work log

| Date | Phase | What was done | Files created/changed | Next action | Issues |
| --- | --- | --- | --- | --- | --- |
| 2026-11-30 | 0 | Removed 23 top-level items while preserving git history and the two source files | workspace root | Recreate Phase 0 foundation | None |
| 2026-11-30 | 0 | Recreated environment, dependency list, planning files and ignore rules | `.venv/`, `requirements.txt`, `.gitignore`, `TODO.md`, `PROGRESS.md`, `DATA_FRESHNESS_CONCERN.md` | Start Phase 1 workbook audit | None |
| 2026-11-30 | 0 | Verified package imports and `pip check` | `.venv/`, `requirements.txt` | Start Phase 1 workbook audit | No broken requirements |
| 2026-11-30 | 1 | Created and executed the workbook audit notebook with validation cells | `notebooks/01_audit_workbook.ipynb`, `DATA_AUDIT.md` | Run the cleaning notebook | Fixed notebook path to use `Path.cwd().parent` |
| 2026-11-30 | 1 | Created and executed the cleaning/database notebook with validation cells | `notebooks/02_build_clean_data.ipynb`, `data/processed/`, `prices.sqlite` | Start Phase 2 | Fixed imputation to eligible series only; 45 rows filled |
| 2026-11-30 | 2 | Created and executed price history, price change, seasonality and market comparison outputs | `notebooks/03_price_trends_and_seasonality.ipynb`, `outputs/analysis/` | Run the fixed-basket notebook | Recreated eligible series after adding change columns |
| 2026-11-30 | 2 | Created and executed the fixed basket, inflation link and findings report | `notebooks/04_fixed_basket_and_inflation_link.ipynb`, `outputs/analysis/findings_report.md` | Start Phase 3 | Index range 90.00–311.41; strongest r = 0.277 |
| 2026-11-30 | 3 | Created and executed the forecasting backtest with validation tuning | `notebooks/05_forecasting_backtest.ipynb`, `outputs/forecasts/`, `prices.sqlite` | Build anomaly alerts | 651 forecasts; 72 metrics; 0 failures; naive wins all horizons |
| 2026-11-30 | 3 | Created and executed anomaly alerts with z-scores and Isolation Forest | `notebooks/06_anomaly_alerts.ipynb`, `outputs/forecasts/alerts.csv`, `alert_summary.md`, `alert_timeline.html`, `prices.sqlite` | Start Phase 4 dashboard | 151 alerts; 69 Isolation Forest alerts; 53 overlap |
| 2026-12-06 | merge | Merged `project-setup` (juju1240): `.verification/` pipeline + dashboard; removed broken `app.py` and committed artifacts; fixed notebook 02 imputation (45 rows now interpolated, was NaN); fixed `requirements.txt` typo | whole repo | Phase 5 testing/delivery | Two pipelines coexist by design; see Pipeline layout |
| 2026-12-06 | 4 | Ran `.verification` pipeline end-to-end: run_pipeline, historical_analysis, train_forecasts (54 runs, 3215 predictions, 0 failures), build_alerts (227+227 alerts); `pytest .verification/tests` 11 passed; dashboard serves on Streamlit | `.verification/data/processed/` | Phase 5: clean-machine run + user testing + report/slides | Fixed `audit_workbook.py` workbook path (expects repo root, not `.verification/`) |

## How to pick up where I left off

1. Read `DATA_FRESHNESS_CONCERN.md` and the decisions above.
2. Check the first unchecked item in `TODO.md`.
3. Do that one item, then update this file with the date, what you did, files changed and the next action.
4. If you stop halfway, write the exact command or thought you were about to run.

## Known issues / watch list

- Data ends July 2023; never claim current prices or live monitoring.
- Version 1 uses only the workbook; source verification is deferred.
- `priceflag` values and unit conversions need documented handling.
- Wholesale market prices and consumer inflation are different measures.
- A fixed-basket index has been rebuilt; the workbook FPI is not used for the inflation comparison because its basket may change over time.
- Phases 1–3 artifacts exist; Phase 4–5 artifacts do not exist in this restarted cycle yet.
| 2026-12-15 | 4 | Dashboard plain-language layer: Summary page, per-page "what this page is telling you" cards (theme-aware containers, moved above intros), Forecast check card extended with most-accurate model, why-it-won, future direction and buyer/seller suggestions | `.verification/app/streamlit_app.py`, `TODO.md` | Phase 6 dashboard v2 items added (training visualization, in-dashboard training, framework evaluation) | Streamlit theming limits noted; Dash is lowest-friction alternative since charts are Plotly |
| 2026-12-15 | 3 | Added model-training visualizations to notebooks: nb05 gained experiment-layout timeline, SARIMA summary+diagnostics, ACF/PACF, RF feature importance, predicted-vs-actual, error-by-horizon and a learning curve (7 new charts); nb06 gained z-score and Isolation Forest score distributions; installed matplotlib==3.10.8 for statsmodels diagnostics | `notebooks/05_forecasting_backtest.ipynb`, `notebooks/06_anomaly_alerts.ipynb`, `requirements.txt`, `TODO.md` | Phase 5 testing/delivery; Phase 6 HTML dashboard decision recorded | Both notebooks re-executed clean: 0 errors, asserts pass |
