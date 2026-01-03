"""
Platform adapters for different cryptocurrency exchanges.
"""
from .base import BasePlatform
from .binance import BinancePlatform
from .coinbase import CoinbasePlatform
from .coingecko import CoinGeckoPlatform

__all__ = ['BasePlatform', 'BinancePlatform', 'CoinbasePlatform', 'CoinGeckoPlatform']

