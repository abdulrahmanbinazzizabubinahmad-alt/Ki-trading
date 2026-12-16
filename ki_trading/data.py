import pandas as pd
import yfinance as yf


def download_history(symbol: str, period: str = "2y") -> pd.DataFrame:
    data = yf.download(
        symbol,
        period=period,
        interval="1d",
        auto_adjust=True,
        progress=False,
        actions=False,
    )
    if data.empty:
        raise ValueError(f"No market data returned for {symbol}")

    if isinstance(data.columns, pd.MultiIndex):
        data = data.xs(symbol, axis=1, level=1)
    data = data.rename(columns=str.lower)
    return data.dropna()
