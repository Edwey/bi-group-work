CREATE TABLE model_runs (
    run_id TEXT PRIMARY KEY,
    series_id TEXT NOT NULL REFERENCES series(series_id),
    model TEXT NOT NULL,
    model_version TEXT NOT NULL,
    training_cutoff TEXT NOT NULL
);

CREATE TABLE forecasts (
    run_id TEXT NOT NULL REFERENCES model_runs(run_id),
    forecast_origin TEXT NOT NULL,
    target_month TEXT NOT NULL,
    horizon INTEGER NOT NULL CHECK (horizon BETWEEN 1 AND 3),
    prediction REAL NOT NULL,
    lower_bound REAL,
    upper_bound REAL,
    PRIMARY KEY (run_id, forecast_origin, target_month)
);

CREATE TABLE model_metrics (
    run_id TEXT NOT NULL REFERENCES model_runs(run_id),
    horizon INTEGER NOT NULL CHECK (horizon BETWEEN 1 AND 3),
    target_count INTEGER NOT NULL CHECK (target_count >= 0),
    mae REAL,
    rmse REAL,
    mape REAL,
    PRIMARY KEY (run_id, horizon)
);

CREATE TABLE alerts (
    series_id TEXT NOT NULL REFERENCES series(series_id),
    date TEXT NOT NULL,
    method TEXT NOT NULL,
    change_pct REAL,
    severity TEXT NOT NULL,
    explanation TEXT NOT NULL,
    PRIMARY KEY (series_id, date, method)
);

CREATE TABLE price_index (
    index_version TEXT NOT NULL,
    date TEXT NOT NULL,
    base_period TEXT NOT NULL,
    coverage REAL NOT NULL,
    index_value REAL,
    mom_pct REAL,
    yoy_pct REAL,
    PRIMARY KEY (index_version, date)
);
