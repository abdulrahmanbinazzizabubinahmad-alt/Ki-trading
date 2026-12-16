from dataclasses import dataclass
from typing import Optional
import pandas as pd

from .config import Settings
from .features import make_features
from .model import FEATURE_COLUMNS, build_model


@dataclass
class BacktestResult:
    final_value: float
    buy_hold_value: float
    trades: int
    accuracy: float


def backtest(prices: pd.DataFrame, settings: Optional[Settings] = None) -> BacktestResult:
    settings = settings or Settings()
    frame = make_features(prices)
    if len(frame) < 100:
        raise ValueError("At least 100 usable daily bars are required")

    cash = settings.capital
    shares = 0.0
    trades = 0
    correct = 0
    predictions = 0

    for i in range(80, len(frame)):
        train = frame.iloc[:i]
        current = frame.iloc[i]
        model = build_model()
        model.fit(train[FEATURE_COLUMNS], train["target"])

        buy_probability = model.predict_proba(
            current[FEATURE_COLUMNS].to_frame().T
        )[0][1]
        close = prices.loc[current.name, "close"]
        if i + 1 >= len(frame):
            continue

        prediction = int(buy_probability >= settings.buy_threshold)
        actual = int(frame.iloc[i]["target"])
        correct += prediction == actual
        predictions += 1

        if prediction == 1 and shares == 0:
            shares = cash * settings.max_position_fraction / close
            cash -= shares * close
            trades += 1
        elif prediction == 0 and shares > 0:
            cash += shares * close
            shares = 0.0
            trades += 1

    close = prices.loc[frame.index[-1], "close"]
    final_value = cash + shares * close
    first_close = prices.loc[frame.index[0], "close"]
    buy_hold_value = settings.capital * close / first_close

    return BacktestResult(
        final_value=round(final_value, 2),
        buy_hold_value=round(buy_hold_value, 2),
        trades=trades,
        accuracy=round(correct / predictions, 4) if predictions else 0.0,
    )
