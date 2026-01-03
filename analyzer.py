"""
Price analyzer for detecting arbitrage opportunities.
"""
import asyncio
from typing import List, Dict, Optional, Tuple
from platforms.base import BasePlatform


class PriceData:
    """Container for price data from a platform."""
    
    def __init__(self, platform_name: str, symbol: str, price: Optional[float], currency: str = 'USDT'):
        self.platform_name = platform_name
        self.symbol = symbol
        self.price = price
        self.currency = currency
    
    def __repr__(self):
        return f"PriceData(platform={self.platform_name}, symbol={self.symbol}, price={self.price})"


class ArbitrageOpportunity:
    """Container for arbitrage opportunity data."""
    
    def __init__(self, symbol: str, buy_platform: str, buy_price: float,
                 sell_platform: str, sell_price: float, profit_percentage: float):
        self.symbol = symbol
        self.buy_platform = buy_platform
        self.buy_price = buy_price
        self.sell_platform = sell_platform
        self.sell_price = sell_price
        self.profit_percentage = profit_percentage
    
    def __repr__(self):
        return (f"ArbitrageOpportunity(symbol={self.symbol}, "
                f"buy={self.buy_platform}@{self.buy_price:.2f}, "
                f"sell={self.sell_platform}@{self.sell_price:.2f}, "
                f"profit={self.profit_percentage:.2f}%)")
    
    def to_message(self, language: str = 'en') -> str:
        """Format the opportunity as a user-friendly message."""
        if language == 'ru':
            return (
                f"🚨 <b>Обнаружена возможность арбитража!</b>\n\n"
                f"💰 <b>Криптовалюта:</b> {self.symbol}\n"
                f"📊 <b>Потенциальная прибыль:</b> {self.profit_percentage:.2f}%\n\n"
                f"📉 <b>Купить на {self.buy_platform}:</b> ${self.buy_price:.2f}\n"
                f"📈 <b>Продать на {self.sell_platform}:</b> ${self.sell_price:.2f}\n\n"
                f"💵 <b>Разница в цене:</b> ${self.sell_price - self.buy_price:.2f}"
            )
        else:
            return (
                f"🚨 <b>Arbitrage Opportunity Detected!</b>\n\n"
                f"💰 <b>Cryptocurrency:</b> {self.symbol}\n"
                f"📊 <b>Profit Potential:</b> {self.profit_percentage:.2f}%\n\n"
                f"📉 <b>Buy on {self.buy_platform}:</b> ${self.buy_price:.2f}\n"
                f"📈 <b>Sell on {self.sell_platform}:</b> ${self.sell_price:.2f}\n\n"
                f"💵 <b>Price Difference:</b> ${self.sell_price - self.buy_price:.2f}"
            )


class PriceAnalyzer:
    """
    Analyzes cryptocurrency prices across multiple platforms
    and detects arbitrage opportunities.
    """
    
    def __init__(self, platforms: List[BasePlatform], min_profit_percentage: float = 1.0):
        """
        Initialize the price analyzer.
        
        Args:
            platforms: List of platform adapters to monitor
            min_profit_percentage: Minimum profit percentage to trigger alert (default: 1.0%)
        """
        self.platforms = platforms
        self.min_profit_percentage = min_profit_percentage
    
    async def get_all_prices(self, symbol: str, currency: str = 'USDT') -> List[PriceData]:
        """
        Fetch prices for a cryptocurrency from all platforms.
        
        Args:
            symbol: Cryptocurrency symbol (e.g., 'BTC', 'ETH')
            currency: Quote currency (default: 'USDT')
        
        Returns:
            List of PriceData objects
        """
        tasks = []
        for platform in self.platforms:
            tasks.append(self._get_platform_price(platform, symbol, currency))
        
        results = await asyncio.gather(*tasks)
        return [price_data for price_data in results if price_data.price is not None]
    
    async def _get_platform_price(self, platform: BasePlatform, 
                                   symbol: str, currency: str) -> PriceData:
        """Helper method to fetch price from a single platform."""
        try:
            price = await platform.get_price(symbol, currency)
            return PriceData(platform.get_name(), symbol, price, currency)
        except Exception as e:
            print(f"Error getting price from {platform.get_name()}: {e}")
            return PriceData(platform.get_name(), symbol, None, currency)
    
    def find_arbitrage_opportunities(self, price_data: List[PriceData]) -> List[ArbitrageOpportunity]:
        """
        Find arbitrage opportunities from price data.
        
        Args:
            price_data: List of PriceData objects
        
        Returns:
            List of ArbitrageOpportunity objects
        """
        if len(price_data) < 2:
            return []
        
        opportunities = []
        
        # Sort by price
        sorted_prices = sorted(price_data, key=lambda x: x.price)
        
        # Compare lowest price with all higher prices
        lowest = sorted_prices[0]
        
        for price in sorted_prices[1:]:
            profit_percentage = ((price.price - lowest.price) / lowest.price) * 100
            
            if profit_percentage >= self.min_profit_percentage:
                opportunity = ArbitrageOpportunity(
                    symbol=lowest.symbol,
                    buy_platform=lowest.platform_name,
                    buy_price=lowest.price,
                    sell_platform=price.platform_name,
                    sell_price=price.price,
                    profit_percentage=profit_percentage
                )
                opportunities.append(opportunity)
        
        return opportunities
    
    async def analyze_symbol(self, symbol: str, currency: str = 'USDT') -> List[ArbitrageOpportunity]:
        """
        Analyze a single cryptocurrency for arbitrage opportunities.
        
        Args:
            symbol: Cryptocurrency symbol (e.g., 'BTC', 'ETH')
            currency: Quote currency (default: 'USDT')
        
        Returns:
            List of ArbitrageOpportunity objects
        """
        price_data = await self.get_all_prices(symbol, currency)
        return self.find_arbitrage_opportunities(price_data)
    
    async def analyze_multiple_symbols(self, symbols: List[str], 
                                       currency: str = 'USDT') -> Dict[str, List[ArbitrageOpportunity]]:
        """
        Analyze multiple cryptocurrencies for arbitrage opportunities.
        
        Args:
            symbols: List of cryptocurrency symbols
            currency: Quote currency (default: 'USDT')
        
        Returns:
            Dictionary mapping symbols to their arbitrage opportunities
        """
        results = {}
        
        for symbol in symbols:
            opportunities = await self.analyze_symbol(symbol, currency)
            if opportunities:
                results[symbol] = opportunities
        
        return results
    
    def format_price_comparison(self, price_data: List[PriceData]) -> str:
        """
        Format price data as a comparison table.
        
        Args:
            price_data: List of PriceData objects
        
        Returns:
            Formatted string for display
        """
        if not price_data:
            return "No price data available."
        
        symbol = price_data[0].symbol
        currency = price_data[0].currency
        
        sorted_prices = sorted(price_data, key=lambda x: x.price)
        
        message = f"<b>💱 {symbol}/{currency} Price Comparison</b>\n\n"
        
        for i, price in enumerate(sorted_prices, 1):
            emoji = "🟢" if i == 1 else "🔴" if i == len(sorted_prices) else "🟡"
            message += f"{emoji} <b>{price.platform_name}:</b> ${price.price:.2f}\n"
        
        # Add price range
        if len(sorted_prices) > 1:
            price_range = sorted_prices[-1].price - sorted_prices[0].price
            percentage_diff = (price_range / sorted_prices[0].price) * 100
            message += f"\n📊 <b>Price Range:</b> ${price_range:.2f} ({percentage_diff:.2f}%)"
        
        return message

