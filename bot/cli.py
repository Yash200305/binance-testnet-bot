import argparse
from bot.orders import place_order
from bot.logging_config import setup_logging
from dotenv import load_dotenv

def main():
    setup_logging()
    load_dotenv()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (Required for LIMIT)")

    args = parser.parse_args()

    # Print clear output summary
    print("\n--- Order Request Summary ---")
    print(f"Symbol:   {args.symbol.upper()}")
    print(f"Side:     {args.side.upper()}")
    print(f"Type:     {args.type.upper()}")
    print(f"Quantity: {args.quantity}")
    if args.type.upper() == "LIMIT":
        print(f"Price:    {args.price}")
    print("-----------------------------\n")

    try:
        response = place_order(args.symbol, args.side, args.type, args.quantity, args.price)
        
        print("✅ Order Placed Successfully!")
        print(f"Order ID:     {response.get('orderId')}")
        print(f"Status:       {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        if response.get('avgPrice'):
             print(f"Avg Price:    {response.get('avgPrice')}")
             
    except Exception as e:
        print(f"❌ Order Failed: {str(e)}")

if __name__ == "__main__":
    main()