# Binance Futures Trading Bot - Testnet

A comprehensive Python trading bot for Binance Futures Testnet with support for multiple order types, robust error handling, and detailed logging.

## Features

### Core Requirements 
-  Market orders (BUY/SELL)
-  Limit orders (BUY/SELL)
-  Command-line interface (CLI)
-  Input validation
-  Comprehensive logging
-  Error handling
-  Order status tracking
-  Account balance viewing

### Bonus Features 🎁
-  Stop-Limit orders
-  Order cancellation
-  Real-time price checking
-  Enhanced CLI with menu system
-  Detailed order execution reporting

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Binance Testnet Account**
   - Register at: https://testnet.binancefuture.com
   - Generate API Key and Secret from account settings

## Installation

### Step 1: Clone or Download the Code

Save the `trading_bot.py` file to your local machine.

### Step 2: Install Dependencies

```bash
pip install python-binance
```

Or install from requirements file:

```bash
pip install -r requirements.txt
```

Create a `requirements.txt` file with:
```
python-binance==1.0.19
```

## Setup Binance Testnet

### 1. Register Account
- Visit: https://testnet.binancefuture.com
- Click "Register" and create an account
- Verify your email

### 2. Get Test Funds
- Log into your testnet account
- Navigate to the wallet section
- Request test USDT (usually available via a faucet button)

### 3. Generate API Credentials
- Go to API Management in your account settings
- Create a new API key
- **IMPORTANT:** Enable "Futures" permissions
- Save your API Key and Secret Key securely
- Add your IP to the whitelist (or select "Unrestricted")

## Usage

### Running the Bot

```bash
python trading_bot.py
```

### Initial Setup
When you first run the bot, you'll be prompted to enter:
- API Key
- API Secret

The bot will test the connection and display your account balance.

### CLI Menu Options

```
1. Place Market Order      - Execute immediate buy/sell at market price
2. Place Limit Order       - Set buy/sell order at specific price
3. Place Stop-Limit Order  - Advanced order with stop trigger
4. Check Order Status      - View status of existing order
5. Cancel Order           - Cancel a pending order
6. View Account Balance   - Check your USDT balance and P&L
7. Get Current Price      - Check real-time price for any symbol
8. Exit                   - Close the application
```

## Example Usage

### Placing a Market Order
```
Enter your choice: 1
Enter symbol: BTCUSDT
Enter side: BUY
Enter quantity: 0.001

 Market order placed successfully!
Order ID: 12345678
```

### Placing a Limit Order
```
Enter your choice: 2
Enter symbol: ETHUSDT
Enter side: SELL
Enter quantity: 0.1
Enter limit price: 2500.50

 Limit order placed successfully!
Order ID: 87654321
```

### Placing a Stop-Limit Order (BONUS)
```
Enter your choice: 3
Enter symbol: BTCUSDT
Enter side: SELL
Enter quantity: 0.001
Enter stop price: 65000
Enter limit price: 64900

 Stop-limit order placed successfully!
Order ID: 11223344
```

## Logging

The bot creates detailed log files for every session:
- **Filename Format:** `trading_bot_YYYYMMDD_HHMMSS.log`
- **Location:** Same directory as the script

### Log Contents
- API connection status
- All order placements and responses
- Validation errors
- API errors with codes
- Order execution details
- Balance checks
- Timestamps for all operations

## Code Structure

```
trading_bot.py
│
├── BasicBot Class
│   ├── __init__()              # Initialize client and test connection
│   ├── _test_connection()      # Verify API credentials
│   ├── _validate_order_params() # Input validation
│   ├── place_market_order()    # Market order execution
│   ├── place_limit_order()     # Limit order execution
│   ├── place_stop_limit_order() # Stop-limit orders (BONUS)
│   ├── get_order_status()      # Check order status
│   ├── cancel_order()          # Cancel existing orders
│   ├── get_account_balance()   # Fetch balance info
│   ├── get_current_price()     # Get current market price
│   └── _log_order_details()    # Detailed logging
│
└── CLI Interface
    ├── main()                  # Main application loop
    ├── print_menu()            # Display menu
    └── get_user_input()        # Validated input handling
```

## Error Handling

The bot handles multiple error scenarios:
-  Invalid API credentials
-  Network connectivity issues
-  Invalid order parameters
-  Insufficient balance
-  Invalid symbols
-  API rate limits
-  Order execution failures

All errors are logged with detailed information for debugging.

## Security Best Practices

1. **Never share your API keys**
2. **Use testnet for development**
3. **Enable IP whitelist on API keys**
4. **Don't commit API keys to version control**
5. **Regularly rotate API keys**

## Testing Checklist

- [ ] Bot initializes successfully with API credentials
- [ ] Market BUY order executes
- [ ] Market SELL order executes
- [ ] Limit BUY order places correctly
- [ ] Limit SELL order places correctly
- [ ] Stop-Limit order places correctly
- [ ] Order status retrieval works
- [ ] Order cancellation works
- [ ] Balance display is accurate
- [ ] Price fetching works for various symbols
- [ ] Logs are generated with all operations
- [ ] Error messages are clear and helpful

## Common Trading Pairs for Testing

- `BTCUSDT` - Bitcoin
- `ETHUSDT` - Ethereum
- `BNBUSDT` - Binance Coin
- `ADAUSDT` - Cardano
- `SOLUSDT` - Solana

## Troubleshooting

### "API connection failed"
- Verify your API key and secret are correct
- Check if Futures permission is enabled
- Ensure your IP is whitelisted

### "Insufficient balance"
- Request test funds from the testnet faucet
- Check your available balance (Menu option 6)

### "Invalid symbol"
- Ensure you're using correct format: `BTCUSDT` (uppercase, no spaces)
- Check if the symbol is available on Futures

### "Order validation failed"
- Verify quantity is greater than 0
- For limit orders, ensure price is specified
- Check minimum order size for the symbol

## Development Notes

- Built with `python-binance` library v1.0.19
- Uses Binance Futures USDT-M contracts
- Testnet base URL: https://testnet.binancefuture.com
- Supports both REST API calls
- Implements proper exception handling from `binance.exceptions`

## Future Enhancements

Potential additions for production use:
- WebSocket support for real-time data
- TWAP (Time-Weighted Average Price) orders
- Grid trading strategy
- OCO (One-Cancels-Other) orders
- Position management
- Risk management rules
- Backtesting capabilities
- GUI interface

## License

This project is created for educational purposes as part of a hiring assessment.

## Contact

For questions about this implementation, please contact through the application process.

---

**Note:** This bot is designed for testnet use only. Always test thoroughly before considering any live trading implementation.