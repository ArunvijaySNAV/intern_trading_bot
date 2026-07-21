# Binance Futures Testnet Trading Bot

This is a deterministic Python CLI application that interacts with the Binance Futures Testnet (USDT-M) to place MARKET and LIMIT orders.

## Requirements
- Python 3.8+
- Binance Testnet Account (API Key & Secret)

## Setup Instructions

1. **Create and Activate a Virtual Environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables**
   - Copy the `.env.example` file to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and fill in your Binance Futures Testnet API key and secret:
     ```env
     BINANCE_API_KEY=your_testnet_api_key_here
     BINANCE_API_SECRET=your_testnet_api_secret_here
     ```

## Usage

The CLI supports both `MARKET` and `LIMIT` orders for `BUY` and `SELL` sides.

### Arguments:
- `--symbol`: Trading pair symbol (e.g., BTCUSDT)
- `--side`: Order side (`BUY` or `SELL`)
- `--type`: Order type (`MARKET` or `LIMIT`)
- `--quantity`: Order quantity (must be a positive float)
- `--price`: Order price (required for `LIMIT` orders, must be a positive float)

### Examples

**1. Market Order (Buy)**
Place a MARKET buy order for 0.01 BTCUSDT:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**2. Limit Order (Sell)**
Place a LIMIT sell order for 0.01 BTCUSDT at a price of 90000:
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 90000
```

## Logging
The application uses dual-logging:
- **Console Output**: Clean and formatted summary of requests and responses.
- **File Logging (`trading_bot.log`)**: Detailed logs including request payloads, full API responses, and stack traces if an error occurs.

## Assumptions
- The bot exclusively connects to the Binance Futures Testnet (`https://testnet.binancefuture.com`).
- For LIMIT orders, the `timeInForce` parameter is hardcoded to `GTC` (Good Till Canceled).
- Input symbols do not need to be case sensitive (e.g., `btcusdt` is converted to `BTCUSDT`).
