import logging

def place_order(client, symbol, side, order_type, quantity, price = None):

    logging.info(f"Order Request: {symbol} {side} {order_type} qty = {quantity} price = {price}")

    params = {
        "symbol" : symbol.upper(),
        "side" : side.upper(),
        "type" : order_type.upper(),
        "quantity" : quantity,
    }

    if order_type.upper() == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    response = client.futures_create_order(
    **params,
    newOrderRespType="RESULT"
)

    logging.info(f"Order Response: {response}")

    return response