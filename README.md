# Binance Futures Testnet Trading Bot

A lightweight, command-line Python trading bot built for the Binance Futures Testnet (USDT-M). This project was developed to demonstrate backend engineering fundamentals, API integration, and secure payload handling without relying on external wrapper libraries like `python-binance`.

## 🚀 Features

* **Direct REST API Integration:** Communicates directly with the Binance Futures API using the `requests` library.
* **Secure Authentication:** Implements custom HMAC SHA-256 signature generation for private endpoints.
* **Bulletproof Execution:** Features automated server-time synchronization to dynamically fetch Binance's exact server time, bypassing local clock drift and completely preventing `-1021 recvWindow` timestamp errors.
* **Layered Architecture:** Clean separation of concerns between the API client wrapper, business/order logic, and the command-line interface.
* **Audit Ready:** Configured with the `logging` module to automatically capture API payloads, responses, and network errors to a local `.log` file.

## 🛠️ Prerequisites

* Python 3.x
* A [Binance Futures Testnet](https://testnet.binancefuture.com/) account
* Testnet API Key and Secret Key

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Yash200305/binance-testnet-bot.git
   cd trading_bot
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the root directory (do not commit this file) and add your Binance Testnet credentials:
   ```text
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_secret_key_here
   ```

## 💻 Usage

The bot is executed via the `run.py` script using command-line arguments. It accepts inputs for the trading symbol, order side, order type, quantity, and price.

### **Market Order Example**
Places a MARKET order to instantly buy 0.01 BTC:
```bash
python run.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### **Limit Order Example**
Places a LIMIT order to sell 0.01 BTC at a specific price:
```bash
python run.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 95000
```

## 📂 Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Direct REST client, HMAC signing, & time sync
│   ├── orders.py          # Business logic for endpoint formatting
│   ├── validators.py      # Pre-API input validation logic
│   ├── logging_config.py  # Logger setup for audit trails
│   └── cli.py             # argparse CLI entry point & user output
│
├── logs/                  # Auto-generated directory for execution logs
├── .env                   # Ignored environment variables file
├── README.md              # Project documentation
├── requirements.txt       # Dependency list
└── run.py                 # Convenience script for CLI execution
```