import pandas as pd

from scripts.train_forecasts import features, rolling_predictions, split_series


def test_split_is_chronological_and_counts_only_observations():
    dates = pd.date_range("2020-01-01", periods=11, freq="MS")
    values = pd.Series([1, 2, 3, None, 4, 5, 6, 7, 8, 9, 10], index=dates)
    cutoff = split_series(values)
    assert cutoff == pd.Timestamp("2020-09-01")
    assert values.loc[:cutoff].count() == 8
    assert values.loc[cutoff + pd.offsets.MonthBegin(1):].count() == 2


def test_forecast_inputs_do_not_change_when_future_prices_change():
    index = pd.date_range("2020-01-01", periods=16, freq="MS")
    history = pd.Series(range(16), index=index, dtype=float)
    altered = history.copy()
    origin = index[12]
    altered.loc[index[13]:] *= 100
    pd.testing.assert_frame_equal(features(history).loc[:origin], features(altered).loc[:origin])
    expected = rolling_predictions("naive", None, history, origin, origin)
    assert rolling_predictions("naive", None, altered, origin, origin) == expected
    assert [row[2] for row in expected] == [1, 2, 3]
    assert [row[3] for row in expected] == [12.0, 12.0, 12.0]
