import argparse
import os
import sys
from dotenv import load_dotenv

from bot.validators import validate_inputs
from bot.client import BinanceFuturesClient
from bot.logging_config import logger

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet CLI Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", type=str, required=True, dest="order_type", help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT orders)")
    
    args = parser.parse_args()
    
    # Load environment variables
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        logger.error("API credentials missing. Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env")
        sys.exit(1)
        
    try:
        symbol, side, order_type, quantity, price = validate_inputs(
            args.symbol, args.side, args.order_type, args.quantity, args.price
        )
        
        logger.info("--- Request Summary ---")
        logger.info(f"Symbol:   {symbol}")
        logger.info(f"Side:     {side}")
        logger.info(f"Type:     {order_type}")
        logger.info(f"Quantity: {quantity}")
        if price:
            logger.info(f"Price:    {price}")
        logger.info("-----------------------")
        
        client = BinanceFuturesClient(api_key, api_secret, testnet=True)
        
        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        logger.info("--- Order Response ---")
        logger.info(f"Status:     {response.get('status')}")
        logger.info(f"Order ID:   {response.get('orderId')}")
        logger.info(f"Exec Qty:   {response.get('executedQty')}")
        logger.info(f"Avg Price:  {response.get('avgPrice', response.get('price'))}")
        logger.info("Result:     SUCCESS")
        logger.info("----------------------")
        
    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        logger.error("Result:     FAILURE")
        sys.exit(1)
    except Exception as e:
        logger.error("Execution Error")
        logger.error("Result:     FAILURE")
        sys.exit(1)

if __name__ == "__main__":
    main()
