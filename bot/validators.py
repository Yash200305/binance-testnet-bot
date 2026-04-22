def validate_order_input(symbol, side, order_type, quantity, price):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("A valid price is required for LIMIT orders.")
    return True