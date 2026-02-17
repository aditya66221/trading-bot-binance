# Binance Futures Testnet Trading Bot

## Overview

This is a simple Python CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

The project demonstrates:

* Clean modular structure
* CLI input validation
* Error handling
* Binance API integration

---

## Setup Instructions

### 1. Clone repo or unzip folder

```
cd trading_bot
```

### 2. Create virtual environment

```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Add API keys

Create `.env` file:

```
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret
```

Make sure Testnet is enabled.

---

## How to Run

### MARKET order example

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.003
```

### LIMIT order example

```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.003 --price 40000
```

---

## Output Example

```
--- Order Summary ---
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.003

--- Order Response ---
Order ID: XXXXX
Status: FILLED
Executed Qty: 0.003
Avg Price: XXXXX

✅ Order placed successfully
```

---

## Assumptions

* Uses Binance Futures Testnet only
* Minimum notional rule applies (~$100)
* Requires valid API credentials

---

## Requirements

* Python 3.x
* python-binance
* python-dotenv
