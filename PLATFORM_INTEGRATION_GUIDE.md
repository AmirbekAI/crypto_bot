# Platform Integration Guide 🔌

A step-by-step guide for adding new cryptocurrency exchange platforms to the Arbitrage Bot.

## Table of Contents

1. [Overview](#overview)
2. [Quick Start](#quick-start)
3. [Detailed Guide](#detailed-guide)
4. [Platform Examples](#platform-examples)
5. [Testing](#testing)
6. [Common Issues](#common-issues)

## Overview

Adding a new platform requires:

1. Creating a platform adapter class
2. Implementing the `get_price()` method
3. Registering the platform in the bot

**Time required**: 15-30 minutes for most exchanges

## Quick Start

### 1. Create Platform File

Create `platforms/yourexchange.py`:

```python
from .base import BasePlatform
import aiohttp
from typing import Optional

class YourExchangePlatform(BasePlatform):
    BASE_URL = "https://api.yourexchange.com"
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("YourExchange", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        try:
            # Build API request
            pair = f"{symbol}{currency}"
            url = f"{self.BASE_URL}/ticker/price"
            params = {'symbol': pair}
            
            # Make async request
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        return float(data['price'])
                    return None
        except Exception as e:
            print(f"Error fetching price from YourExchange: {e}")
            return None
```

### 2. Register Platform

Add to `platforms/__init__.py`:

```python
from .yourexchange import YourExchangePlatform

__all__ = [..., 'YourExchangePlatform']
```

### 3. Initialize in Bot

Add to `bot.py` in `initialize_platforms()`:

```python
from platforms import YourExchangePlatform

AVAILABLE_PLATFORMS = {
    # ... existing platforms
    'yourexchange': YourExchangePlatform(),
}
```

### 4. Test

```bash
python bot.py
# Then in Telegram:
# /platforms
# /check BTC
```

## Detailed Guide

### Understanding the Base Class

All platforms inherit from `BasePlatform`:

```python
class BasePlatform(ABC):
    def __init__(self, name: str, api_key: Optional[str] = None):
        self.name = name
        self.api_key = api_key
    
    @abstractmethod
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        """
        Must return:
        - float: current price
        - None: if price unavailable or error
        """
        pass
```

### Key Requirements

1. **Async Method**: Use `async def` for `get_price()`
2. **Error Handling**: Always wrap in try/except
3. **Return Type**: `Optional[float]` - return `None` on errors
4. **Timeout**: Use 10-second timeout for API calls
5. **Symbol Format**: Handle different exchange formats (BTC/USDT, BTCUSDT, BTC-USDT)

### API Call Pattern

Standard pattern for all platforms:

```python
async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
    try:
        # 1. Build URL and parameters
        url = f"{self.BASE_URL}/endpoint"
        params = {'symbol': f"{symbol}{currency}"}
        
        # 2. Make async HTTP request
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url, 
                params=params,
                timeout=aiohttp.ClientTimeout(total=10)
            ) as response:
                # 3. Check status
                if response.status == 200:
                    data = await response.json()
                    # 4. Extract and return price
                    return float(data['price'])
                return None
    except Exception as e:
        # 5. Log error and return None
        print(f"Error fetching price from {self.name}: {e}")
        return None
```

## Platform Examples

### Example 1: Kraken

```python
# platforms/kraken.py
from .base import BasePlatform
import aiohttp
from typing import Optional

class KrakenPlatform(BasePlatform):
    BASE_URL = "https://api.kraken.com/0/public"
    
    # Kraken uses specific pair formats
    PAIR_MAPPING = {
        'BTC': 'XBT',  # Kraken uses XBT for Bitcoin
    }
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("Kraken", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        try:
            # Map symbol (Kraken uses XBT instead of BTC)
            kraken_symbol = self.PAIR_MAPPING.get(symbol, symbol)
            
            # Kraken pair format: XXBTZUSD
            pair = f"X{kraken_symbol}Z{currency}"
            if currency == 'USDT':
                pair = f"X{kraken_symbol}ZUSD"  # Kraken doesn't have USDT for all pairs
            
            url = f"{self.BASE_URL}/Ticker"
            params = {'pair': pair}
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        if 'result' in data:
                            # Get first result key
                            result_key = list(data['result'].keys())[0]
                            # Get last trade closed price
                            price = float(data['result'][result_key]['c'][0])
                            return price
                    return None
        except Exception as e:
            print(f"Error fetching price from Kraken: {e}")
            return None
```

### Example 2: KuCoin

```python
# platforms/kucoin.py
from .base import BasePlatform
import aiohttp
from typing import Optional

class KuCoinPlatform(BasePlatform):
    BASE_URL = "https://api.kucoin.com/api/v1"
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("KuCoin", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        try:
            # KuCoin uses dash format: BTC-USDT
            pair = f"{symbol}-{currency}"
            url = f"{self.BASE_URL}/market/orderbook/level1"
            params = {'symbol': pair}
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        if data.get('code') == '200000' and 'data' in data:
                            # Get best bid/ask average
                            price = float(data['data']['price'])
                            return price
                    return None
        except Exception as e:
            print(f"Error fetching price from KuCoin: {e}")
            return None
```

### Example 3: Gemini

```python
# platforms/gemini.py
from .base import BasePlatform
import aiohttp
from typing import Optional

class GeminiPlatform(BasePlatform):
    BASE_URL = "https://api.gemini.com/v1"
    
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("Gemini", api_key)
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        try:
            # Gemini uses lowercase and USD instead of USDT
            quote_currency = 'USD' if currency == 'USDT' else currency
            pair = f"{symbol}{quote_currency}".lower()
            
            url = f"{self.BASE_URL}/pubticker/{pair}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        data = await response.json()
                        # Get last price
                        return float(data['last'])
                    return None
        except Exception as e:
            print(f"Error fetching price from Gemini: {e}")
            return None
```

## Testing

### 1. Unit Test

Create `test_platform.py`:

```python
import asyncio
from platforms.yourexchange import YourExchangePlatform

async def test_platform():
    platform = YourExchangePlatform()
    
    # Test multiple symbols
    symbols = ['BTC', 'ETH', 'SOL']
    
    for symbol in symbols:
        price = await platform.get_price(symbol, 'USDT')
        if price:
            print(f"✅ {symbol}: ${price:.2f}")
        else:
            print(f"❌ {symbol}: Failed to fetch price")
    
    # Test availability
    is_available = await platform.is_available()
    print(f"\nPlatform available: {is_available}")

if __name__ == '__main__':
    asyncio.run(test_platform())
```

Run:
```bash
python test_platform.py
```

### 2. Integration Test

After adding to bot:

```bash
python bot.py
```

In Telegram:
```
/platforms  # Check if your platform is listed
/check BTC  # Verify prices from all platforms
/compare ETH  # Detailed comparison
```

## Common Issues

### Issue 1: Symbol Format Mismatch

**Problem**: Exchange uses different symbol format

**Solution**: Map symbols in your platform class

```python
class YourPlatform(BasePlatform):
    SYMBOL_MAP = {
        'BTC': 'BITCOIN',
        'ETH': 'ETHEREUM',
    }
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        mapped_symbol = self.SYMBOL_MAP.get(symbol, symbol)
        # ... use mapped_symbol
```

### Issue 2: Currency Not Supported

**Problem**: Exchange doesn't support USDT pairs

**Solution**: Map to supported currency

```python
async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
    # Map USDT to USD if USDT not supported
    quote_currency = 'USD' if currency == 'USDT' else currency
    # ... use quote_currency
```

### Issue 3: Complex API Response

**Problem**: API returns nested data structure

**Solution**: Navigate the structure carefully

```python
async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
    try:
        # ... make request
        data = await response.json()
        
        # Navigate complex structure
        if 'result' in data and 'data' in data['result']:
            price_data = data['result']['data']
            if 'price' in price_data:
                return float(price_data['price'])
        
        return None
    except (KeyError, ValueError, TypeError) as e:
        print(f"Error parsing response: {e}")
        return None
```

### Issue 4: Rate Limiting

**Problem**: Too many API requests

**Solution**: Add rate limiting

```python
import time

class YourPlatform(BasePlatform):
    def __init__(self, api_key: Optional[str] = None):
        super().__init__("YourExchange", api_key)
        self.last_request_time = 0
        self.min_request_interval = 1.0  # seconds
    
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        # Rate limiting
        current_time = time.time()
        time_since_last_request = current_time - self.last_request_time
        
        if time_since_last_request < self.min_request_interval:
            await asyncio.sleep(self.min_request_interval - time_since_last_request)
        
        self.last_request_time = time.time()
        
        # ... rest of implementation
```

### Issue 5: Authentication Required

**Problem**: API requires authentication

**Solution**: Add authentication headers

```python
class YourPlatform(BasePlatform):
    async def get_price(self, symbol: str, currency: str = 'USDT') -> Optional[float]:
        try:
            url = f"{self.BASE_URL}/price"
            
            headers = {}
            if self.api_key:
                headers['X-API-Key'] = self.api_key
            
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    url, 
                    headers=headers,
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    # ... process response
```

## Best Practices

1. **Always handle errors gracefully** - return `None` instead of raising exceptions
2. **Use timeouts** - prevent hanging requests
3. **Log errors** - use print() or logging for debugging
4. **Test thoroughly** - test multiple symbols and error cases
5. **Document peculiarities** - add comments for exchange-specific behavior
6. **Check API documentation** - understand rate limits and requirements
7. **Use async/await properly** - don't block the event loop

## API Documentation Links

Common exchanges:

- **Binance**: https://binance-docs.github.io/apidocs/
- **Coinbase**: https://docs.cloud.coinbase.com/
- **Kraken**: https://docs.kraken.com/rest/
- **KuCoin**: https://docs.kucoin.com/
- **Gemini**: https://docs.gemini.com/rest-api/
- **Bitfinex**: https://docs.bitfinex.com/docs
- **Huobi**: https://huobiapi.github.io/docs/
- **OKX**: https://www.okx.com/docs-v5/

## Checklist

Before submitting your platform integration:

- [ ] Class inherits from `BasePlatform`
- [ ] `get_price()` method is async
- [ ] Returns `Optional[float]`
- [ ] Handles errors with try/except
- [ ] Uses 10-second timeout
- [ ] Added to `platforms/__init__.py`
- [ ] Added to `bot.py` initialization
- [ ] Tested with at least 3 different symbols
- [ ] Verified with `/platforms` command
- [ ] Checked arbitrage detection works

## Need Help?

1. Check existing platform implementations in `platforms/` directory
2. Review the `base.py` class documentation
3. Test API endpoints using curl or Postman first
4. Read the exchange's API documentation
5. Look for Python SDK or examples from the exchange

---

**Happy Integrating! 🚀**

