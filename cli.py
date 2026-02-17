import argparse

from bot.client import get_client
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_type,
    validate_quantity,
    validate_price,
)




def main():
    # Start logging

    # CLI argument parser
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        # Validate inputs
        validate_side(args.side)
        validate_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)

        # Create Binance client
        client = get_client()

        # Show request summary
        print("\n--- Order Summary ---")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.price:
            print(f"Price: {args.price}")

        # Place order
        response = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
        )

        # Print response nicely
        print("\n--- Order Response (Raw) ---")
        print(response)


        print("\n✅ Order placed successfully")

    except Exception as e:
        print("\n❌ Error:", e)


if __name__ == "__main__":
    main()
