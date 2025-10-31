"""
Binance Futures Testnet Trading Bot
Author: [Your Name]
Date: October 29, 2025
Description: A comprehensive trading bot for Binance Futures Testnet with support for
             multiple order types, CLI interface, and robust error handling.
"""

import logging
import sys
import json
from datetime import datetime
from typing import Optional, Dict, Any
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'trading_bot_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class BasicBot:
    """
    A trading bot for Binance Futures Testnet supporting multiple order types
    and comprehensive error handling.
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize the trading bot with API credentials.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Whether to use testnet (default: True)
        """
        try:
            self.client = Client(api_key, api_secret, testnet=testnet)
            if testnet:
                self.client.API_URL = 'https://testnet.binancefuture.com'
            
            logger.info("Bot initialized successfully")
            logger.info(f"Using {'TESTNET' if testnet else 'LIVE'} environment")
            
            # Test connection
            self._test_connection()
            
        except Exception as e:
            logger.error(f"Failed to initialize bot: {str(e)}")
            raise
    
    def _test_connection(self):
        """Test API connection and log account information."""
        try:
            account_info = self.client.futures_account()
            logger.info("API connection successful")
            logger.info(f"Account balance: {account_info.get('totalWalletBalance', 'N/A')} USDT")
        except BinanceAPIException as e:
            logger.error(f"API connection failed: {e.message}")
            raise
    
    def _validate_order_params(self, symbol: str, side: str, order_type: str, 
                               quantity: float, price: Optional[float] = None) -> bool:
        """
        Validate order parameters before submission.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            order_type: Order type ('MARKET', 'LIMIT', etc.)
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            
        Returns:
            bool: True if validation passes
        """
        # Validate side
        if side.upper() not in ['BUY', 'SELL']:
            logger.error(f"Invalid side: {side}. Must be 'BUY' or 'SELL'")
            return False
        
        # Validate quantity
        if quantity <= 0:
            logger.error(f"Invalid quantity: {quantity}. Must be greater than 0")
            return False
        
        # Validate price for limit orders
        if order_type.upper() == 'LIMIT' and (price is None or price <= 0):
            logger.error(f"Invalid price for LIMIT order: {price}")
            return False
        
        logger.info(f"Order parameters validated: {symbol} {side} {order_type} qty={quantity}")
        return True
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Optional[Dict[str, Any]]:
        """
        Place a market order on Binance Futures.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            
        Returns:
            Order response dict or None if failed
        """
        try:
            # Validate parameters
            if not self._validate_order_params(symbol, side, 'MARKET', quantity):
                return None
            
            logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
            
            # Place the order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            
            logger.info(f"Market order placed successfully: {json.dumps(order, indent=2)}")
            self._log_order_details(order)
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing market order: {e.message} (Code: {e.code})")
            return None
        except BinanceOrderException as e:
            logger.error(f"Order exception: {e.message} (Code: {e.code})")
            return None
        except Exception as e:
            logger.error(f"Unexpected error placing market order: {str(e)}")
            return None
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, 
                         price: float, time_in_force: str = 'GTC') -> Optional[Dict[str, Any]]:
        """
        Place a limit order on Binance Futures.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force (default: 'GTC' - Good Till Cancel)
            
        Returns:
            Order response dict or None if failed
        """
        try:
            # Validate parameters
            if not self._validate_order_params(symbol, side, 'LIMIT', quantity, price):
                return None
            
            logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
            
            # Place the order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                timeInForce=time_in_force,
                quantity=quantity,
                price=price
            )
            
            logger.info(f"Limit order placed successfully: {json.dumps(order, indent=2)}")
            self._log_order_details(order)
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing limit order: {e.message} (Code: {e.code})")
            return None
        except BinanceOrderException as e:
            logger.error(f"Order exception: {e.message} (Code: {e.code})")
            return None
        except Exception as e:
            logger.error(f"Unexpected error placing limit order: {str(e)}")
            return None
    
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float,
                              stop_price: float, price: float, 
                              time_in_force: str = 'GTC') -> Optional[Dict[str, Any]]:
        """
        Place a stop-limit order on Binance Futures (BONUS FEATURE).
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Order quantity
            stop_price: Stop trigger price
            price: Limit price after stop is triggered
            time_in_force: Time in force (default: 'GTC')
            
        Returns:
            Order response dict or None if failed
        """
        try:
            if not self._validate_order_params(symbol, side, 'STOP', quantity, price):
                return None
            
            if stop_price <= 0:
                logger.error(f"Invalid stop price: {stop_price}")
                return None
            
            logger.info(f"Placing STOP_LIMIT order: {side} {quantity} {symbol} "
                       f"stop@{stop_price} limit@{price}")
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='STOP',
                timeInForce=time_in_force,
                quantity=quantity,
                price=price,
                stopPrice=stop_price
            )
            
            logger.info(f"Stop-limit order placed successfully: {json.dumps(order, indent=2)}")
            self._log_order_details(order)
            
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Binance API error placing stop-limit order: {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error placing stop-limit order: {str(e)}")
            return None
    
    def get_order_status(self, symbol: str, order_id: int) -> Optional[Dict[str, Any]]:
        """
        Get the status of a specific order.
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Order status dict or None if failed
        """
        try:
            logger.info(f"Fetching order status: {symbol} order_id={order_id}")
            
            order = self.client.futures_get_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            logger.info(f"Order status: {order['status']}")
            return order
            
        except BinanceAPIException as e:
            logger.error(f"Error fetching order status: {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching order status: {str(e)}")
            return None
    
    def cancel_order(self, symbol: str, order_id: int) -> bool:
        """
        Cancel an existing order.
        
        Args:
            symbol: Trading pair
            order_id: Order ID to cancel
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            logger.info(f"Cancelling order: {symbol} order_id={order_id}")
            
            result = self.client.futures_cancel_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            logger.info(f"Order cancelled successfully: {json.dumps(result, indent=2)}")
            return True
            
        except BinanceAPIException as e:
            logger.error(f"Error cancelling order: {e.message}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error cancelling order: {str(e)}")
            return False
    
    def get_account_balance(self) -> Optional[Dict[str, Any]]:
        """
        Get account balance information.
        
        Returns:
            Account balance dict or None if failed
        """
        try:
            logger.info("Fetching account balance")
            
            account = self.client.futures_account()
            balance = {
                'totalWalletBalance': account.get('totalWalletBalance'),
                'availableBalance': account.get('availableBalance'),
                'totalUnrealizedProfit': account.get('totalUnrealizedProfit')
            }
            
            logger.info(f"Account balance: {json.dumps(balance, indent=2)}")
            return balance
            
        except BinanceAPIException as e:
            logger.error(f"Error fetching account balance: {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching balance: {str(e)}")
            return None
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """
        Get current market price for a symbol.
        
        Args:
            symbol: Trading pair
            
        Returns:
            Current price or None if failed
        """
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol.upper())
            price = float(ticker['price'])
            logger.info(f"Current price for {symbol}: {price}")
            return price
            
        except BinanceAPIException as e:
            logger.error(f"Error fetching price: {e.message}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error fetching price: {str(e)}")
            return None
    
    def _log_order_details(self, order: Dict[str, Any]):
        """Log detailed order information."""
        logger.info("="*60)
        logger.info("ORDER DETAILS:")
        logger.info(f"  Order ID: {order.get('orderId')}")
        logger.info(f"  Symbol: {order.get('symbol')}")
        logger.info(f"  Side: {order.get('side')}")
        logger.info(f"  Type: {order.get('type')}")
        logger.info(f"  Status: {order.get('status')}")
        logger.info(f"  Quantity: {order.get('origQty')}")
        logger.info(f"  Price: {order.get('price', 'MARKET')}")
        logger.info(f"  Executed Qty: {order.get('executedQty')}")
        logger.info(f"  Avg Price: {order.get('avgPrice', 'N/A')}")
        logger.info(f"  Time: {datetime.fromtimestamp(order.get('updateTime', 0)/1000)}")
        logger.info("="*60)


def print_menu():
    """Display the CLI menu."""
    print("\n" + "="*60)
    print("BINANCE FUTURES TRADING BOT - TESTNET")
    print("="*60)
    print("1. Place Market Order")
    print("2. Place Limit Order")
    print("3. Place Stop-Limit Order (BONUS)")
    print("4. Check Order Status")
    print("5. Cancel Order")
    print("6. View Account Balance")
    print("7. Get Current Price")
    print("8. Exit")
    print("="*60)


def get_user_input(prompt: str, input_type=str, min_val=None):
    """Get and validate user input."""
    while True:
        try:
            value = input_type(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Value must be greater than {min_val}")
                continue
            return value
        except ValueError:
            print(f"Invalid input. Please enter a valid {input_type.__name__}")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user")
            return None


def main():
    """Main CLI interface for the trading bot."""
    print("\n" + "="*60)
    print("WELCOME TO BINANCE FUTURES TRADING BOT")
    print("="*60)
    
    # Get API credentials
    print("\nPlease enter your Binance Testnet API credentials:")
    api_key = input("API Key: ").strip()
    api_secret = input("API Secret: ").strip()
    
    if not api_key or not api_secret:
        print("Error: API credentials are required")
        return
    
    try:
        # Initialize bot
        bot = BasicBot(api_key, api_secret, testnet=True)
        print("\n Bot initialized successfully!")
        
        # Main loop
        while True:
            print_menu()
            choice = get_user_input("\nEnter your choice (1-8): ", int)
            
            if choice is None:
                continue
            
            if choice == 1:  # Market Order
                print("\n--- PLACE MARKET ORDER ---")
                symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Enter side (BUY/SELL): ").strip().upper()
                quantity = get_user_input("Enter quantity: ", float, 0)
                
                if quantity:
                    result = bot.place_market_order(symbol, side, quantity)
                    if result:
                        print(f"\n Market order placed successfully!")
                        print(f"Order ID: {result['orderId']}")
                    else:
                        print("\n✗ Failed to place market order. Check logs for details.")
            
            elif choice == 2:  # Limit Order
                print("\n--- PLACE LIMIT ORDER ---")
                symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Enter side (BUY/SELL): ").strip().upper()
                quantity = get_user_input("Enter quantity: ", float, 0)
                price = get_user_input("Enter limit price: ", float, 0)
                
                if quantity and price:
                    result = bot.place_limit_order(symbol, side, quantity, price)
                    if result:
                        print(f"\n Limit order placed successfully!")
                        print(f"Order ID: {result['orderId']}")
                    else:
                        print("\n✗ Failed to place limit order. Check logs for details.")
            
            elif choice == 3:  # Stop-Limit Order
                print("\n--- PLACE STOP-LIMIT ORDER ---")
                symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                side = input("Enter side (BUY/SELL): ").strip().upper()
                quantity = get_user_input("Enter quantity: ", float, 0)
                stop_price = get_user_input("Enter stop price: ", float, 0)
                price = get_user_input("Enter limit price: ", float, 0)
                
                if quantity and stop_price and price:
                    result = bot.place_stop_limit_order(symbol, side, quantity, stop_price, price)
                    if result:
                        print(f"\n Stop-limit order placed successfully!")
                        print(f"Order ID: {result['orderId']}")
                    else:
                        print("\n✗ Failed to place stop-limit order. Check logs for details.")
            
            elif choice == 4:  # Check Order Status
                print("\n--- CHECK ORDER STATUS ---")
                symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                order_id = get_user_input("Enter order ID: ", int, 0)
                
                if order_id:
                    result = bot.get_order_status(symbol, order_id)
                    if result:
                        print(f"\n Order Status: {result['status']}")
                        print(f"Executed Qty: {result['executedQty']}/{result['origQty']}")
                    else:
                        print("\n✗ Failed to fetch order status. Check logs for details.")
            
            elif choice == 5:  # Cancel Order
                print("\n--- CANCEL ORDER ---")
                symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                order_id = get_user_input("Enter order ID: ", int, 0)
                
                if order_id:
                    if bot.cancel_order(symbol, order_id):
                        print("\n Order cancelled successfully!")
                    else:
                        print("\n✗ Failed to cancel order. Check logs for details.")
            
            elif choice == 6:  # View Balance
                print("\n--- ACCOUNT BALANCE ---")
                balance = bot.get_account_balance()
                if balance:
                    print(f"\nTotal Wallet Balance: {balance['totalWalletBalance']} USDT")
                    print(f"Available Balance: {balance['availableBalance']} USDT")
                    print(f"Unrealized P&L: {balance['totalUnrealizedProfit']} USDT")
                else:
                    print("\n✗ Failed to fetch balance. Check logs for details.")
            
            elif choice == 7:  # Get Current Price
                print("\n--- GET CURRENT PRICE ---")
                symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                price = bot.get_current_price(symbol)
                if price:
                    print(f"\nCurrent price of {symbol}: {price} USDT")
                else:
                    print("\n✗ Failed to fetch price. Check logs for details.")
            
            elif choice == 8:  # Exit
                print("\nThank you for using the trading bot!")
                logger.info("Bot shutdown initiated by user")
                break
            
            else:
                print("\n✗ Invalid choice. Please select 1-8.")
            
            input("\nPress Enter to continue...")
    
    except Exception as e:
        logger.error(f"Fatal error in main loop: {str(e)}")
        print(f"\n✗ Fatal error: {str(e)}")
        print("Check the log file for details.")


if __name__ == "__main__":
    main()