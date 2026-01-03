"""
CoinGecko platform adapter.
"""
import aiohttp
from typing import Optional
from .base import BasePlatform


class CoinGeckoPlatform(BasePlatform):
    """
    CoinGecko API adapter.
    Provides aggregated price data from multiple exchanges.
    """
    
    BASE_URL = "https://api.coingecko.com/api/v3"
    
    # Mapping of common symbols to CoinGecko IDs
    SYMBOL_TO_ID = {
        'BTC': 'bitcoin',
        'ETH': 'ethereum',
        'USDT': 'tether',
        'BNB': 'binancecoin',
        'SOL': 'solana',
        'XRP': 'ripple',
        'ADA': 'cardano',
        'DOGE': 'dogecoin',
        'DOT': 'polkadot',
        'MATIC': 'matic-network',
        'LTC': 'litecoin',
        'AVAX': 'avalanche-2',
        'LINK': 'chainlink',
        'UNI': 'uniswap',
    }
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("CoinGecko", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        """
        Get current price from CoinGecko.
        
        Args:
            symbol: Cryptocurrency symbol (e.g., 'BTC', 'ETH')
            currency: Quote currency (default: 'USDT')
        
        Returns:
            Current price as float, or None if not available
        """
        try:
            # Convert symbol to CoinGecko ID
            coin_id = self.SYMBOL_TO_ID.get(symbol.upper())
            if not coin_id:
                print(f"Symbol {symbol} not found in CoinGecko mapping")
                return None
            
            # CoinGecko uses 'usd' for USDT
            vs_currency = 'usd' if currency.upper() == 'USDT' else currency.lower()
            
            url = f"{self.BASE_URL}/simple/price"
            params = {
                'ids': coin_id,
                'vs_currencies': vs_currency
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        if coin_id in data and vs_currency in data[coin_id]:
                            return float(data[coin_id][vs_currency])
                    return None
        except Exception as e:
            print(f"Error fetching price from CoinGecko: {e}")
            return None

