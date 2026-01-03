"""
Coinbase platform adapter.
"""
import aiohttp
from typing import Optional
from .base import BasePlatform


class CoinbasePlatform(BasePlatform):
    """
    Coinbase exchange adapter.
    Uses public API, no authentication required for price data.
    """
    
    BASE_URL = "https://api.coinbase.com/v2"
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("Coinbase", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        """
        Get current price from Coinbase.
        
        Args:
            symbol: Cryptocurrency symbol (e.g., 'BTC', 'ETH')
            currency: Quote currency (default: 'USDT')
        
        Returns:
            Current price as float, or None if not available
        """
        try:
            # Coinbase uses USD for most pairs
            quote_currency = 'USD' if currency == 'USDT' else currency
            trading_pair = f"{symbol}-{quote_currency}"
            url = f"{self.BASE_URL}/prices/{trading_pair}/spot"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        return float(data['data']['amount'])
                    return None
        except Exception as e:
            print(f"Error fetching price from Coinbase: {e}")
            return None

