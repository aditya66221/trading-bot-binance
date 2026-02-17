def validate_side(side: str):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    
def validate_type(order_type: str):
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        raise ValueError("Type must be MARKET or LIMIT")
    
def validate_quantity(qty: float):
    if qty <= 0:
        raise ValueError("Quantity must be greater than 0")
    

def validate_price(price, order_type):
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("LIMIT order requires valid price")
    