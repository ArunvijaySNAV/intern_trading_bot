import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            logger.debug("Binance Futures Client initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {e}", exc_info=True)
            raise

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}" + (f" at {price}" if order_type == 'LIMIT' else " at Market Price"))
        
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity
        }
        
        if order_type == 'LIMIT':
            params['timeInForce'] = 'GTC'
            params['price'] = price
            
        logger.debug(f"API Request Payload: {params}")
            
        try:
            # We must use the futures specific order function
            response = self.client.futures_create_order(**params)
            logger.debug(f"API Response Object: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Exception occurred: {e}", exc_info=True)
            raise
        except BinanceRequestException as e:
            logger.error(f"Binance Request Exception occurred (Network timeout etc): {e}", exc_info=True)
            raise
        except Exception as e:
            logger.error(f"An unexpected error occurred: {e}", exc_info=True)
            raise
