# KI Trading MVP

Lokales Paper-Trading-System fuer US-Aktien und ETFs mit Alpaca.

Die Strategie berechnet technische Merkmale, trainiert ein logistisches
Modell und erzeugt Signale fuer den naechsten Handelstag. Zuerst
backtesten, danach Paper-Trading.

## Installation

```bash
cd ki-trading
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Backtest

```bash
python -m ki_trading backtest --symbols AAPL MSFT --capital 10000
```

## Paper-Trading

Alpaca-Paper-Credentials in `.env` eintragen und danach:

```bash
python -m ki_trading paper --symbols AAPL MSFT
```

Standardwert: maximal 20 % des Eigenkapitals pro Symbol. Der laufende
Paper-Trade hat keine Live-Order-Power fuer Guthaben oder reale Aktien;
`ALPACA_PAPER=true` wird beim Alpaca-Client erzwungen.

