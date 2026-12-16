import numpy as np
import pandas as pd

from ki_trading.features import make_features
from ki_trading.backtest import backtest
from ki_trading.config import Settings


def test_make_features_returns_target_and_no_nans():
    index = pd.date_range("2024-01-01", periods=30)
    close = pd.Series(np.linspace(100, 130, 30), index=index)
    prices = pd.DataFrame(
        {"close": close, "volume": np.linspace(1_000, 2_000, 30)},
        index=index,
    )

    frame = make_features(prices)

    assert "target" in frame
    assert not frame.isna().any().any()


def test_backtest_runs_on_synthetic_history():
    index = pd.date_range("2024-01-01", periods=220, freq="B")
    close = pd.Series(
        100 + np.sin(np.arange(220) / 8) * 5 + np.arange(220) * 0.1,
        index=index,
    )
    prices = pd.DataFrame(
        {"close": close, "volume": np.linspace(1_000, 2_000, 220)},
        index=index,
    )

    result = backtest(prices, Settings(capital=10_000))

    assert result.final_value > 0
    assert result.buy_hold_value > 0
