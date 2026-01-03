"""
Base class for platform adapters.
All platform integrations should inherit from this class.
"""
from abc import ABC, abstractmethod
from typing import Dict, Optional


class BasePlatform(ABC):
    """
    Abstract base class for cryptocurrency platform adapters.
    
    To add a new platform:
    1. Create a new file in the platforms directory
    2. Inherit from BasePlatform
    3. Implement get_price() method
    4. Add the platform to AVAILABLE_PLATFORMS in bot.py
    """
    
    def __init__(self, name: str, api_key: Optional[str] = None):
        self.name = name
        self.api_key = api_key
    
    @abstractmethod
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        """
        Get the current price of a cryptocurrency.
        
        Args:
            symbol: Cryptocurrency symbol (e.g., 'BTC', 'ETH')
            currency: Quote currency (default: 'USDT')
        
        Returns:
            Current price as float, or None if not available
        """
        pass
    
    def get_name(self) -> str:
        """Get the platform name."""
        return self.name
    
    async def is_available(self) -> bool:
        """
        Check if the platform is available and responding.
        Override this method if you need custom availability checks.
        """
        try:
            # Try to get BTC price as a health check
            price = await self.get_price('BTC', 'USDT')
            return price is not None
        except Exception:
            return False

