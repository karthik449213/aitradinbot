import os
import logging
from typing import Any, Dict

from binance import AsyncClient, Client as SyncClient
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger(__name__)


class BinanceClient:
    """Wrapper around the python-binance client configured for Futures Testnet."""

    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        self._sync_client = None

    def _get_sync_client(self):
        if self._sync_client is None:
            logger.debug("Initializing Binance sync client (testnet=%s)", self.testnet)
            self._sync_client = SyncClient(
                api_key=self.api_key,
                api_secret=self.api_secret,
                testnet=self.testnet,
                base_url="https://testnet.binancefuture.com" if self.testnet else None,
            )
        return self._sync_client

    def create_order(
        self, symbol: str, side: str, order_type: str, quantity: float, price: float = None
    ) -> Dict[str, Any]:
        """Place an order on Binance Futures.

        Returns the raw response from the API.
        """
        client = self._get_sync_client()
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }
        if order_type == "LIMIT":
            if price is None:
                raise ValueError("Price must be provided for LIMIT orders")
            params["price"] = price
            # Ensure timeInForce when limit
            params["timeInForce"] = "GTC"

        logger.info("Sending order create request: %s", params)
        try:
            response = client.futures_create_order(**params)
            logger.info("Order response: %s", response)
            return response
        except BinanceAPIException as e:
            logger.error("Binance API error: %s", e)
            raise
        except BinanceRequestException as e:
            logger.error("Network error when contacting Binance: %s", e)
            raise

    def close(self):
        if self._sync_client:
            self._sync_client.close_connection()
            self._sync_client = None
