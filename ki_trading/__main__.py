import argparse

from .backtest import backtest
from .config import Settings
from .data import download_history
from .alpaca_paper import submit_paper_exit_and_entry
from .features import make_features
from .model import FEATURE_COLUMNS, build_model


def latest_signal(symbol: str, settings: Settings) -> tuple[str, float]:
    prices = download_history(symbol)
    frame = make_features(prices)
    train = frame.iloc[:-1]
    model = build_model()
    model.fit(train[FEATURE_COLUMNS], train["target"])
    probability = model.predict_proba(
        frame.iloc[-1][FEATURE_COLUMNS].to_frame().T
    )[0][1]
    signal = "BUY" if probability >= settings.buy_threshold else "WAIT"
    return signal, probability


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple KI trading MVP")
    sub = parser.add_subparsers(dest="command", required=True)

    backtest_parser = sub.add_parser("backtest")
    backtest_parser.add_argument("--symbols", nargs="+", required=True)
    backtest_parser.add_argument("--capital", type=float, default=10_000.0)

    paper_parser = sub.add_parser("paper")
    paper_parser.add_argument("--symbols", nargs="+", required=True)

    args = parser.parse_args()
    settings = Settings(capital=args.capital) if hasattr(args, "capital") else Settings()

    if args.command == "backtest":
        for symbol in args.symbols:
            result = backtest(download_history(symbol), settings)
            print(
                f"{symbol}: final=${result.final_value:.2f}, "
                f"buy_hold=${result.buy_hold_value:.2f}, "
                f"trades={result.trades}, accuracy={result.accuracy:.1%}"
            )

    elif args.command == "paper":
        for symbol in args.symbols:
            signal, probability = latest_signal(symbol, settings)
            print(f"{symbol}: {signal} (probability={probability:.1%})")
            if signal == "BUY":
                print(
                    submit_paper_exit_and_entry(
                        symbol, settings.max_position_fraction
                    )
                )


if __name__ == "__main__":
    main()
