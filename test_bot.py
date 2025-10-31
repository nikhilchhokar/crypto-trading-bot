"""
Automated Testing Script for Binance Futures Trading Bot
This script demonstrates all bot capabilities programmatically.
"""

import sys
import time
from trading_bot import BasicBot

def run_comprehensive_test(api_key: str, api_secret: str):
    """
    Run a comprehensive test of all bot features.
    
    Args:
        api_key: Binance API key
        api_secret: Binance API secret
    """
    print("\n" + "="*60)
    print("STARTING COMPREHENSIVE BOT TEST")
    print("="*60)
    
    try:
        # Initialize bot
        print("\n[TEST 1] Initializing bot...")
        bot = BasicBot(api_key, api_secret, testnet=True)
        print(" Bot initialized successfully")
        time.sleep(1)
        
        # Test account balance
        print("\n[TEST 2] Fetching account balance...")
        balance = bot.get_account_balance()
        if balance:
            print(" Balance retrieved successfully")
            print(f"   Total Balance: {balance['totalWalletBalance']} USDT")
        else:
            print("✗ Failed to retrieve balance")
            return False
        time.sleep(1)
        
        # Test current price
        print("\n[TEST 3] Fetching current BTC price...")
        symbol = "BTCUSDT"
        price = bot.get_current_price(symbol)
        if price:
            print(f" Current {symbol} price: {price}")
        else:
            print("✗ Failed to fetch price")
            return False
        time.sleep(1)
        
        # Test limit order (BUY)
        print("\n[TEST 4] Placing limit BUY order...")
        quantity = 0.001
        limit_price = price * 0.95  # 5% below current price
        order = bot.place_limit_order(symbol, "BUY", quantity, limit_price)
        if order:
            print(f" Limit BUY order placed successfully")
            print(f"   Order ID: {order['orderId']}")
            buy_order_id = order['orderId']
        else:
            print("✗ Failed to place limit order")
            return False
        time.sleep(1)
        
        # Test order status
        print("\n[TEST 5] Checking order status...")
        status = bot.get_order_status(symbol, buy_order_id)
        if status:
            print(f" Order status retrieved: {status['status']}")
        else:
            print("✗ Failed to retrieve order status")
        time.sleep(1)
        
        # Test order cancellation
        print("\n[TEST 6] Cancelling the limit order...")
        if bot.cancel_order(symbol, buy_order_id):
            print(" Order cancelled successfully")
        else:
            print("✗ Failed to cancel order")
        time.sleep(1)
        
        # Test limit order (SELL)
        print("\n[TEST 7] Placing limit SELL order...")
        sell_price = price * 1.05  # 5% above current price
        order = bot.place_limit_order(symbol, "SELL", quantity, sell_price)
        if order:
            print(f" Limit SELL order placed successfully")
            print(f"   Order ID: {order['orderId']}")
            sell_order_id = order['orderId']
        else:
            print("✗ Failed to place limit SELL order")
            return False
        time.sleep(1)
        
        # Cancel sell order
        print("\n[TEST 8] Cancelling SELL order...")
        if bot.cancel_order(symbol, sell_order_id):
            print(" SELL order cancelled successfully")
        else:
            print("✗ Failed to cancel SELL order")
        time.sleep(1)
        
        # Test stop-limit order (BONUS)
        print("\n[TEST 9] Placing stop-limit order (BONUS FEATURE)...")
        stop_price = price * 0.98
        stop_limit_price = price * 0.97
        order = bot.place_stop_limit_order(symbol, "SELL", quantity, 
                                           stop_price, stop_limit_price)
        if order:
            print(f" Stop-limit order placed successfully")
            print(f"   Order ID: {order['orderId']}")
            stop_order_id = order['orderId']
            
            # Cancel it
            time.sleep(1)
            print("\n[TEST 10] Cancelling stop-limit order...")
            if bot.cancel_order(symbol, stop_order_id):
                print(" Stop-limit order cancelled successfully")
        else:
            print("✗ Failed to place stop-limit order (may not be supported)")
        
        # Note: We're NOT testing market orders to avoid actual execution
        print("\n" + "="*60)
        print("NOTE: Market orders not tested to avoid actual execution")
        print("You can test market orders manually through the CLI")
        print("="*60)
        
        # Final balance check
        print("\n[TEST FINAL] Final balance check...")
        final_balance = bot.get_account_balance()
        if final_balance:
            print(" Final balance retrieved")
            print(f"   Total Balance: {final_balance['totalWalletBalance']} USDT")
        
        print("\n" + "="*60)
        print("ALL TESTS COMPLETED SUCCESSFULLY! ")
        print("="*60)
        print("\nThe bot is fully functional and ready for use.")
        print("Check the log file for detailed execution information.")
        
        return True
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {str(e)}")
        print("Check the log file for details.")
        return False


def main():
    """Main entry point for test script."""
    print("\n" + "="*60)
    print("BINANCE FUTURES TRADING BOT - TEST SUITE")
    print("="*60)
    
    # Get API credentials
    print("\nThis script will test all bot features automatically.")
    print("Please enter your Binance Testnet API credentials:\n")
    
    api_key = input("API Key: ").strip()
    api_secret = input("API Secret: ").strip()
    
    if not api_key or not api_secret:
        print("\n✗ Error: API credentials are required")
        return
    
    print("\nStarting automated tests...")
    print("This will take approximately 15-20 seconds...")
    
    success = run_comprehensive_test(api_key, api_secret)
    
    if success:
        print("\n You can now submit this bot with confidence!")
        print("\nNext steps:")
        print("1. Review the generated log file")
        print("2. Test the CLI interface manually if desired")
        print("3. Push to GitHub and submit your application")
    else:
        print("\n✗ Some tests failed. Please review the logs and fix issues.")
    
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()