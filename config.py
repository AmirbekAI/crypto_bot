"""
Configuration management for the crypto arbitrage bot.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')

# Price Check Configuration
CHECK_INTERVAL = int(os.getenv('CHECK_INTERVAL', '60'))
MIN_PRICE_DIFFERENCE = float(os.getenv('MIN_PRICE_DIFFERENCE', '1.0'))

# Supported cryptocurrencies (can be modified via bot commands)
DEFAULT_CRYPTOCURRENCIES = ['BTC', 'ETH', 'USDT', 'BNB', 'SOL']

# Platform API configurations
PLATFORM_CONFIGS = {
    'binance': {
        'api_key': os.getenv('BINANCE_API_KEY', ''),
        'api_secret': os.getenv('BINANCE_API_SECRET', ''),
    },
    'coinbase': {
        'api_key': os.getenv('COINBASE_API_KEY', ''),
    },
    'kraken': {
        'api_key': os.getenv('KRAKEN_API_KEY', ''),
    }
}

