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

### iSH unter iOS

In iSH zuerst die Alpine-Pakete und die virtuelle Umgebung installieren:

```bash
cd ~/Ki-trading
apk add python3 py3-pip py3-virtualenv build-base python3-dev openblas-dev gfortran
apk add py3-pandas py3-numpy py3-scikit-learn
python3 -m virtualenv --system-site-packages .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install alpaca-py yfinance python-dotenv pytest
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

