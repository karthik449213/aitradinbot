from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_order_input(
    symbol: str, side: str, order_type: str, quantity: float, price: Optional[float]
):
    errors = []
    if not symbol or not isinstance(symbol, str):
        errors.append("symbol must be a non-empty string")
    side = side.upper() if isinstance(side, str) else side
    if side not in VALID_SIDES:
        errors.append(f"side must be one of {VALID_SIDES}")
    order_type = order_type.upper() if isinstance(order_type, str) else order_type
    if order_type not in VALID_ORDER_TYPES:
        errors.append(f"order_type must be one of {VALID_ORDER_TYPES}")
    try:
        quantity_val = float(quantity)
        if quantity_val <= 0:
            errors.append("quantity must be positive")
    except Exception:
        errors.append("quantity must be a number")
    if order_type == "LIMIT":
        try:
            price_val = float(price)  # type: ignore
            if price_val <= 0:
                errors.append("price must be positive for LIMIT orders")
        except Exception:
            errors.append("price must be provided and be a number for LIMIT orders")
    if errors:
        raise ValueError("; ".join(errors))
