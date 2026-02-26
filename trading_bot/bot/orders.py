from typing import Dict, Any

from .client import BinanceClient
from .validators import validate_order_input


class OrderManager:
    def __init__(self, client: BinanceClient):
        self.client = client

    def place_order(
        self, symbol: str, side: str, order_type: str, quantity: float, price: float = None
    ) -> Dict[str, Any]:
        # Validate input before calling client
        validate_order_input(symbol, side, order_type, quantity, price)
        return self.client.create_order(symbol, side, order_type, quantity, price)
