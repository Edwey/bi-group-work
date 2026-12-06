import numpy as np
import pandas as pd

from scripts.build_alerts import rolling_z_scores


def test_rolling_alert_window_excludes_current_and_future_months():
    observed = pd.Series([-1.0, 0.0, 1.0, -1.0, 0.0, 1.0, 8.0, 999.0])
    scores = rolling_z_scores(observed)
    assert scores.iloc[:6].isna().all()
    assert np.isclose(scores.iloc[6], 8 / observed.iloc[:6].std())
    assert np.isclose(rolling_z_scores(observed.iloc[:7]).iloc[-1], scores.iloc[6])


def test_zero_variance_and_missing_current_do_not_trigger_z_alerts():
    observed = pd.Series([1.0] * 6 + [3.0, np.nan])
    assert rolling_z_scores(observed).isna().all()
