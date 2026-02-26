# Binance Futures Testnet Trading Bot

A simplified Python application to place market and limit orders on Binance Futures Testnet (USDT-M).

## Features

- Place **MARKET** and **LIMIT** orders
- Support both sides: **BUY** and **SELL**
- CLI accepts arguments and validates input
- Logging of requests, responses and errors to a log file
- Structured code with client, order manager, validators and CLI

## Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>  # or extract zip folder
   cd trading_bot
   ```

2. **Create a Python environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate       # Windows
   source venv/bin/activate      # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Obtain Binance Futures Testnet API credentials**
   - Go to https://testnet.binancefuture.com and register an account.
   - Generate API key/secret and enable futures trading.

5. **Set environment variables**
   ```bash
   set BINANACE_API_KEY="YOUR KEY"
   set BINANCE_API_SECRET=your_secret
   ```
   On *nix systems replace `set` with `export`.


## Usage Examples

```bash
python cli.py order BTCUSDT --side BUY --order-type MARKET --quantity 0.001

python cli.py order ETHUSDT --side SELL --order-type LIMIT --quantity 0.1 --price 1500
```

The commands will print a summary of the request and the raw response from Binance. A log file `trading_bot.log` will also be created with detailed request/response entries.

## Log Files

Include two sample files in the `logs/` directory showing at least one market and one limit order, e.g.:

- `logs/market_order.log`
- `logs/limit_order.log`

These files capture the log output from when orders were placed successfully.

## Assumptions

- The application uses environment variables for API credentials for simplicity.
- Only synchronous order placement is implemented; asynchronous support could be added later.
- Errors from the Binance API are bubbled up and printed; a production-grade bot would handle retries and more robust error parsing.

## Structure

```
trading_bot/
  bot/
    __init__.py
    client.py        # Binance client wrapper
    orders.py        # order placement logic
    validators.py    # input validation
    logging_config.py
  cli.py             # CLI entry point
  README.md
  requirements.txt
  logs/              # example log files
```

## Notes

This project is a small demo for a hiring exercise. It is intentionally lightweight and focused on clarity and reusability. Additional features like stop-limit orders or a UI can be layered on as needed.
