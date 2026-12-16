from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    capital: float = 10_000.0
    max_position_fraction: float = 0.20
    lookback_bars: int = 252
    buy_threshold: float = 0.55

