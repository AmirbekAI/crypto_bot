# Crypto Arbitrage Bot 🤖💰

A Telegram bot that monitors cryptocurrency prices across multiple exchanges and alerts you when arbitrage opportunities are detected.

## Features ✨

- **Multi-Platform Price Monitoring**: Tracks prices across Binance, Coinbase, CoinGecko, and more
- **Real-time Arbitrage Detection**: Automatically detects price differences between exchanges
- **Customizable Alerts**: Set your own profit thresholds and monitoring intervals
- **Easy Platform Integration**: Simple architecture for adding new exchanges
- **User-Friendly Commands**: Intuitive Telegram interface for all operations
- **Continuous Monitoring**: Background monitoring with automatic alerts

## Quick Start 🚀

### 1. Prerequisites

- Python 3.8 or higher
- A Telegram account
- Telegram Bot Token (get it from [@BotFather](https://t.me/botfather))

### 2. Installation

```bash
# Clone or navigate to the project directory
cd crypto_bot

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the project root:

```bash
# Copy the example file
cp .env.example .env
```

Edit `.env` and add your Telegram bot token:

```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
CHECK_INTERVAL=60
MIN_PRICE_DIFFERENCE=1.0
```

**Getting a Telegram Bot Token:**
1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` and follow the instructions
3. Copy the token provided
4. Paste it into your `.env` file

### 4. Run the Bot

```bash
python bot.py
```

You should see:
```
🚀 Crypto Arbitrage Bot is starting...
📊 Monitoring 3 platforms
⏱ Check interval: 60 seconds
💰 Minimum profit threshold: 1.0%

✅ Bot is running! Press Ctrl+C to stop.
```

### 5. Start Using

1. Open Telegram and search for your bot
2. Send `/start` to begin
3. Try `/check BTC` to see Bitcoin prices
4. Use `/watch BTC ETH` to start monitoring

## Bot Commands 📱

| Command | Description | Example |
|---------|-------------|---------|
| `/start` | Welcome message and overview | `/start` |
| `/help` | Detailed help information | `/help` |
| `/platforms` | List all integrated exchanges | `/platforms` |
| `/check [SYMBOL]` | Check current prices | `/check BTC` |
| `/compare [SYMBOL]` | Detailed price comparison | `/compare ETH` |
| `/watch [SYMBOLS]` | Start monitoring cryptocurrencies | `/watch BTC ETH SOL` |
| `/unwatch` | Stop monitoring | `/unwatch` |
| `/watchlist` | Show current watchlist | `/watchlist` |
| `/addplatform` | Instructions to add platforms | `/addplatform` |

## Supported Platforms 🔌

Currently integrated exchanges:

1. **Binance** - World's largest crypto exchange
2. **Coinbase** - Popular US-based exchange  
3. **CoinGecko** - Aggregated price data from multiple sources

## Adding New Platforms 🛠️

The bot is designed for easy platform integration. You can add new exchanges in two ways:

### Method 1: Code Integration (Recommended)

1. **Create a new platform file** in the `platforms/` directory:

```python
# platforms/kraken.py
from .base import BasePlatform
import aiohttp

class KrakenPlatform(BasePlatform):
    BASE_URL = "https://api.kraken.com/0/public"
    
    def __init__(self, api_key=None):
        super().__init__("Kraken", api_key)
    
    async def get_price(self, symbol, currency='USDT'):
        try:
            # Kraken uses different pair format
            pair = f"X{symbol}Z{currency}"
            url = f"{self.BASE_URL}/Ticker"
            params = {'pair': pair}
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        # Extract price from Kraken's response format
                        result_key = list(data['result'].keys())[0]
                        price = float(data['result'][result_key]['c'][0])
                        return price
                    return None
        except Exception as e:
            print(f"Error fetching price from Kraken: {e}")
            return None
```

2. **Update `platforms/__init__.py`**:

```python
from .kraken import KrakenPlatform

__all__ = ['BasePlatform', 'BinancePlatform', 'CoinbasePlatform', 
           'CoinGeckoPlatform', 'KrakenPlatform']
```

3. **Add to bot.py** in the `initialize_platforms()` function:

```python
def initialize_platforms():
    global AVAILABLE_PLATFORMS
    
    AVAILABLE_PLATFORMS = {
        'binance': BinancePlatform(),
        'coinbase': CoinbasePlatform(),
        'coingecko': CoinGeckoPlatform(),
        'kraken': KrakenPlatform(),  # Add your new platform
    }
```

4. **Restart the bot** - that's it! Your new platform is integrated.

### Method 2: Dynamic Configuration (Future Enhancement)

Use the `/newplatform` command in Telegram to add platforms without code changes. This feature is templated for future implementation.

## Project Structure 📁

```
crypto_bot/
├── bot.py                 # Main bot application
├── analyzer.py            # Price analysis and arbitrage detection
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .env                  # Your configuration (create this)
├── README.md             # This file
└── platforms/            # Platform adapters
    ├── __init__.py
    ├── base.py           # Base platform class
    ├── binance.py        # Binance integration
    ├── coinbase.py       # Coinbase integration
    └── coingecko.py      # CoinGecko integration
```

## How It Works 🔍

1. **Price Fetching**: The bot queries multiple exchange APIs simultaneously
2. **Price Comparison**: Compares prices across all platforms
3. **Arbitrage Detection**: Calculates profit percentages between platforms
4. **Alert System**: Sends Telegram notifications when opportunities exceed threshold
5. **Continuous Monitoring**: Runs in background checking at configured intervals

## Configuration Options ⚙️

Edit `.env` to customize:

- `TELEGRAM_BOT_TOKEN`: Your bot token from BotFather
- `CHECK_INTERVAL`: Seconds between price checks (default: 60)
- `MIN_PRICE_DIFFERENCE`: Minimum profit % to trigger alert (default: 1.0)

## Example Usage 💡

### Check a Single Cryptocurrency

```
You: /check BTC

Bot: 🔍 Checking BTC prices across all platforms...

💱 BTC/USDT Price Comparison

🟢 Binance: $43250.50
🟡 CoinGecko: $43275.30
🔴 Coinbase: $43390.00

📊 Price Range: $139.50 (0.32%)
```

### Monitor Multiple Cryptocurrencies

```
You: /watch BTC ETH SOL

Bot: ✅ Started monitoring: BTC, ETH, SOL

⏱ Check interval: 60 seconds
📊 Minimum profit threshold: 1.0%

I'll notify you when arbitrage opportunities are detected!

[Later, when opportunity detected...]

🚨 Arbitrage Opportunity Detected!

💰 Cryptocurrency: ETH
📊 Profit Potential: 1.25%

📉 Buy on Binance: $2,250.00
📈 Sell on Coinbase: $2,278.13

💵 Price Difference: $28.13
```

## Important Notes ⚠️

1. **Trading Fees**: Arbitrage calculations don't include trading fees, withdrawal fees, or network fees
2. **Transfer Time**: Moving crypto between exchanges takes time; prices may change
3. **API Rate Limits**: Some exchanges have rate limits on API calls
4. **Market Volatility**: Crypto prices are highly volatile
5. **Do Your Research**: Always verify opportunities before executing trades
6. **Not Financial Advice**: This bot is for informational purposes only

## Troubleshooting 🔧

### Bot doesn't start

- Check that `TELEGRAM_BOT_TOKEN` is set correctly in `.env`
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify you're using Python 3.8+: `python --version`

### No prices showing

- Check your internet connection
- Some platforms may be temporarily unavailable
- Try `/platforms` to see platform status
- Verify the cryptocurrency symbol is correct (use uppercase, e.g., BTC not btc)

### Alerts not working

- Ensure monitoring is active: `/watchlist`
- Check if profit threshold is too high in `.env`
- Verify bot has permission to send messages

## API Rate Limits 📊

To avoid hitting API rate limits:

- Default check interval is 60 seconds
- Bot uses public APIs (no authentication required for basic price data)
- You can add API keys for higher limits (edit `.env`)

## Development 🔨

### Adding Features

The modular architecture makes it easy to extend:

- **New commands**: Add handlers in `bot.py`
- **Custom alerts**: Modify `analyzer.py`
- **Additional platforms**: Follow the platform integration guide above
- **Database storage**: Add persistence for user preferences

### Testing a Platform

```python
# Test your platform integration
import asyncio
from platforms.yourplatform import YourPlatform

async def test():
    platform = YourPlatform()
    price = await platform.get_price('BTC', 'USDT')
    print(f"BTC Price: ${price}")

asyncio.run(test())
```

## Security 🔒

- Never commit your `.env` file to version control
- Keep your bot token secret
- Use read-only API keys when possible
- Be cautious with trading functionality

## Contributing 🤝

To contribute:

1. Add new exchange integrations
2. Improve price analysis algorithms
3. Add new features (e.g., price charts, historical data)
4. Report bugs or suggest improvements

## License 📄

This project is open source and available for educational purposes.

## Support 💬

For questions or issues:

1. Check this README
2. Review the code comments
3. Test with `/help` command in the bot
4. Check platform documentation for API details

## Future Enhancements 🚀

Planned features:

- [ ] Dynamic platform addition via Telegram
- [ ] Price history and charts
- [ ] Multiple fiat currency support
- [ ] Advanced arbitrage calculations (including fees)
- [ ] User preference storage
- [ ] Multi-language support
- [ ] Web dashboard
- [ ] Portfolio tracking

---

**Happy Trading! 📈💎**

*Remember: Always do your own research and never invest more than you can afford to lose.*

