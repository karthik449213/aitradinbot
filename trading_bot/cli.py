import os
import sys
from typing import Optional

import typer

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.logging_config import configure_logging

# root application; can be extended later with other top‑level commands
app = typer.Typer(help="Simple Binance Futures testnet trading bot CLI")

# a sub‑application for order-related actions
order_app = typer.Typer(help="Place and manage orders")
app.add_typer(order_app, name="order")


@order_app.command("place")
def place(
    symbol: str = typer.Argument(..., help="Trading pair symbol, e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: Optional[float] = typer.Option(None, help="Price for LIMIT orders"),
):
    """Place an order on Binance Futures Testnet."""

    # configure logging to file and stdout
    configure_logging()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    if not api_key or not api_secret:
        typer.echo(
            "API credentials must be set in BINANCE_API_KEY and BINANCE_API_SECRET environment variables"
        )
        raise typer.Exit(code=1)

    client = BinanceClient(api_key, api_secret, testnet=True)
    manager = OrderManager(client)

    try:
        response = manager.place_order(symbol, side, order_type, quantity, price)
        typer.echo("Order request sent:")
        typer.echo(
            f"  symbol: {symbol}, side: {side}, type: {order_type}, qty: {quantity}, price: {price}"
        )
        typer.echo("Response:")
        typer.echo(response)
        typer.secho("Order placed successfully", fg="green")
    except Exception as exc:
        typer.secho(f"Error placing order: {exc}", fg="red")
        sys.exit(1)
    finally:
        client.close()


if __name__ == "__main__":
    app()
