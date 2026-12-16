import numpy as np
import pandas as pd


def make_features(prices: pd.DataFrame) -> pd.DataFrame:
    close = prices["close"]
    result = pd.DataFrame(index=prices.index)
    result["return_1d"] = close.pct_change()
    result["return_5d"] = close.pct_change(5)
    result["sma_10"] = close / close.rolling(10).mean() - 1.0
    result["sma_20"] = close / close.rolling(20).mean() - 1.0
    result["volatility_10"] = close.pct_change().rolling(10).std()
    result["volume_change"] = (
        prices["volume"].pct_change()
        if "volume" in prices
        else pd.Series(0.0, index=prices.index)
    )
    result["target"] = np.where(close.shift(-1) > close, 1, 0)
    return result.replace([np.inf, -np.inf], np.nan).dropna()
