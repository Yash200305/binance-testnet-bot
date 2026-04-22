from bot.client import BinanceFuturesClient
from bot.validators import validate_order_input
import logging

logger = logging.getLogger(__name__)

def place_order(symbol, side, order_type, quantity, price=None):
    validate_order_input(symbol, side, order_type, quantity, price)
    
    client = BinanceFuturesClient()
    endpoint = "/fapi/v1/order"

    payload = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        payload["price"] = price
        payload["timeInForce"] = "GTC" # Required by Binance for Limit orders

    logger.info(f"Placing {order_type} order for {quantity} {symbol} ({side})")
    
    return client.send_signed_request("POST", endpoint, payload)