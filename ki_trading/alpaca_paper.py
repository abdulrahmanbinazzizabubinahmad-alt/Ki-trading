import os

from dotenv import load_dotenv


def submit_paper_exit_and_entry(symbol: str, target_fraction: float) -> str:
    load_dotenv()
    if os.getenv("ALPACA_PAPER", "true").lower() != "true":
        raise RuntimeError("Live trading is disabled. Set ALPACA_PAPER=true.")

    api_key = os.getenv("ALPACA_API_KEY")
    api_secret = os.getenv("ALPACA_API_SECRET")
    if not api_key or not api_secret:
        raise RuntimeError(
            "Missing ALPACA_API_KEY or ALPACA_API_SECRET in environment."
        )

    from alpaca.trading.client import TradingClient
    from alpaca.trading.enums import OrderSide, TimeInForce
    from alpaca.trading.requests import MarketOrderRequest

    client = TradingClient(api_key, api_secret, paper=True)
    account = client.get_account()
    if account.trading_blocked:
        raise RuntimeError("Alpaca account trading is blocked.")
    equity = float(account.equity)
    notional = round(equity * target_fraction, 2)
    if notional < 1:
        return "No order: target is below $1"

    request = MarketOrderRequest(
        symbol=symbol,
        notional=notional,
        side=OrderSide.BUY,
        time_in_force=TimeInForce.DAY,
    )
    order = client.submit_order(request)
    return f"Submitted paper buy for {symbol}: {order.status}"
