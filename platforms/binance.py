"""
Binance platform adapter.
"""
import aiohttp
from typing import Optional
from .base import BasePlatform


class BinancePlatform(BasePlatform):
    """
    Binance exchange adapter.
    Uses public API, no authentication required for price data.
    """
    
    BASE_URL = "https://api.binance.com/api/v3"
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("Binance", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        """
        Get current price from Binance.
        
        Args:
            symbol: Cryptocurrency symbol (e.g., 'BTC', 'ETH')
            currency: Quote currency (default: 'USDT')
        
        Returns:
            Current price as float, or None if not available
        """
        try:
            trading_pair = f"{symbol}{currency}"
            url = f"{self.BASE_URL}/ticker/price"
            params = {'symbol': trading_pair}
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        return float(data['price'])
                    return None
        except Exception as e:
            print(f"Error fetching price from Binance: {e}")
            return None

