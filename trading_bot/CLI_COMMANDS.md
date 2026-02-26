# Trading Bot CLI Usage

This repository provides a simple CLI for placing orders on the **Binance Futures Testnet**. It is written in Python and uses a virtual environment (`karthik`) to manage dependencies.

## 🔧 Setup

1. **Activate the virtual environment**
   ```powershell
   cd C:\Users\DLLibrarY\Desktop\aitradingbot\trading_bot
   .\karthik\Scripts\Activate.ps1   # or use activate.bat / activate for other shells
   ```

2. **Install dependencies** (first time or after `requirements.txt` changes):
   ```powershell
   python -m pip install -r requirements.txt
   ```

3. **Set Binance credentials** (testnet keys). The CLI reads these environment variables:
   - `BINANCE_API_KEY`
   - `BINANCE_API_SECRET`

   Example (PowerShell):
   ```powershell
   $env:BINANCE_API_KEY = "your_testnet_key"
   $env:BINANCE_API_SECRET = "your_testnet_secret"
   ```

> ⚠️ **Note:** orders will hit the Binance **Futures testnet** by default. Switch off testnet by modifying `BinanceClient(testnet=True)` in `bot/client.py` if you intend to trade live.

## 📁 Project Structure

```
trading_bot/
├─ cli.py              # Command‑line interface
├─ bot/
│  ├─ client.py        # Binance API wrapper
│  ├─ orders.py        # Order manager
│  ├─ validators.py    # Input validation
│  └─ logging_config.py# Logging setup
└─ requirements.txt    # Python dependencies
``` 

## 🛠 Available CLI Commands

All commands are accessed via `python cli.py` (make sure the venv is active):

### `order` group
Commands related to placing or managing orders.

| Command                                | Description                                  |
|----------------------------------------|----------------------------------------------|
| `order place SYMBOL [OPTIONS]`         | Place a new order on futures testnet.       |

#### `order place`
```
python cli.py order place SYMBOL \
    --side BUY|SELL \
    --order-type MARKET|LIMIT \
    --quantity <float> \
    [--price <float>]         # required for LIMIT
```
- **SYMBOL** – trading pair (e.g. `BTCUSDT`).
- **--side** – `BUY` or `SELL`.
- **--order-type** – `MARKET` or `LIMIT`.
- **--quantity** – order quantity as a positive number.
- **--price** – price for limit orders (must be >0).

Example:
```powershell
python cli.py order place BTCUSDT --side BUY --order-type MARKET --quantity 0.001
```

> The CLI will configure logging, validate inputs, create a client, send the order, and print the raw response. Errors are shown in red.

## 📝 Extending the CLI

- Add new commands by registering additional `typer.Typer()` apps in `cli.py`.
- The `OrderManager` handles validation and delegates to `BinanceClient`.
- Adjust logging options in `bot/logging_config.py`.

## 🧪 Testing & Development

- The codebase uses the test environment by default; you can run commands repeatedly without impacting real funds.
- To perform a manual test, run:
  ```powershell
  python cli.py order place BTCUSDT --side BUY --order-type MARKET --quantity 0.001
  ```
  and inspect the printed response.

---
Feel free to extend the project with features such as:
- Order cancellation
- Fetching current positions or balances
- Switching between testnet and mainnet via CLI flags

Happy trading! 🚀