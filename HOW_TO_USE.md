# How to Use Your Crypto Arbitrage Bot 🤖

Your bot is now running! Here's how to use it.

## Finding Your Bot on Telegram

1. Open Telegram app
2. In the search bar, search for your bot's username
   - You can find this in the message from @BotFather when you created the bot
3. Click on your bot and click "START"

## Basic Commands

### 1. Get Started
```
/start
```
Shows welcome message with available commands.

### 2. Check a Single Cryptocurrency
```
/check BTC
/check ETH
/check SOL
```
Instantly shows current prices across all platforms and alerts if arbitrage opportunities exist.

**Example output:**
```
💱 BTC/USDT Price Comparison

🟢 Binance: $43250.50
🟡 CoinGecko: $43275.30
🔴 Coinbase: $43390.00

📊 Price Range: $139.50 (0.32%)
```

### 3. Compare Prices in Detail
```
/compare ETH
```
Shows detailed price comparison with all platforms listed.

### 4. Start Monitoring (Most Important!)
```
/watch BTC ETH SOL
```
The bot will continuously monitor these cryptocurrencies and send you alerts when arbitrage opportunities are detected.

**Example alert:**
```
🚨 Arbitrage Opportunity Detected!

💰 Cryptocurrency: ETH
📊 Profit Potential: 1.25%

📉 Buy on Binance: $2,250.00
📈 Sell on Coinbase: $2,278.13

💵 Price Difference: $28.13
```

### 5. Check What You're Monitoring
```
/watchlist
```
Shows all cryptocurrencies you're currently monitoring and their status.

### 6. Stop Monitoring
```
/unwatch
```
Stops all price monitoring and alerts.

### 7. See Available Platforms
```
/platforms
```
Lists all integrated exchanges and their online status.

### 8. Get Help
```
/help
```
Shows detailed help information.

## Supported Cryptocurrencies

Popular cryptocurrencies that work on most platforms:
- BTC (Bitcoin)
- ETH (Ethereum)
- SOL (Solana)
- BNB (Binance Coin)
- USDT (Tether)
- XRP (Ripple)
- ADA (Cardano)
- DOGE (Dogecoin)
- DOT (Polkadot)
- MATIC (Polygon)
- LTC (Litecoin)
- AVAX (Avalanche)
- LINK (Chainlink)
- UNI (Uniswap)

## Usage Tips

### Tip 1: Monitor Multiple Cryptocurrencies
```
/watch BTC ETH SOL BNB MATIC
```
Monitor up to 10 different cryptocurrencies simultaneously.

### Tip 2: Use Short Intervals for Active Trading
Edit `.env` file:
```
CHECK_INTERVAL=30  # Check every 30 seconds instead of 60
```
Then restart the bot.

### Tip 3: Set Your Profit Threshold
Edit `.env` file:
```
MIN_PRICE_DIFFERENCE=0.5  # Alert on 0.5% difference instead of 1%
```
Lower threshold = more alerts, Higher threshold = only big opportunities.

### Tip 4: Check Manually Before Trading
Always use `/check [SYMBOL]` to verify the opportunity before executing a trade.

## Example Workflow

**For Passive Monitoring:**
1. Start bot: `/start`
2. Set up watchlist: `/watch BTC ETH SOL`
3. Wait for alerts
4. When alert comes, verify with `/check BTC`
5. Execute trade if opportunity still exists

**For Active Trading:**
1. Check current prices: `/check BTC`
2. If you see opportunity, act quickly
3. Monitor specific coin: `/watch BTC`
4. Get real-time alerts as prices change

## Understanding the Alerts

### Alert Format
```
🚨 Arbitrage Opportunity Detected!

💰 Cryptocurrency: BTC          ← Which coin
📊 Profit Potential: 1.25%      ← Percentage profit
📉 Buy on Binance: $43,250.00   ← Where to buy (cheaper)
📈 Sell on Coinbase: $43,390.00 ← Where to sell (expensive)
💵 Price Difference: $140.00    ← Dollar difference
```

### What It Means
- **Buy on X**: This exchange has the lowest price
- **Sell on Y**: This exchange has the highest price
- **Profit Potential**: Percentage difference (before fees)

## Important Warnings ⚠️

1. **Fees Not Included**: The bot doesn't account for:
   - Trading fees
   - Withdrawal fees
   - Network/gas fees
   - Deposit fees

2. **Price Changes**: Crypto prices change rapidly. Verify before trading!

3. **Transfer Time**: Moving crypto between exchanges takes time (minutes to hours).

4. **Minimum Amounts**: Exchanges have minimum trade amounts.

5. **Verification**: You may need verified accounts on both exchanges.

## Managing the Bot

### Check if Bot is Running
```bash
ps aux | grep "python bot.py"
```

### Stop the Bot
```bash
pkill -f bot.py
```

### Start the Bot
```bash
cd /home/student/Documents/crypto_bot
python bot.py &
```

### View Bot Logs (if running with nohup)
```bash
tail -f bot.log
```

## Customization

### Change Check Interval
Edit `/home/student/Documents/crypto_bot/.env`:
```
CHECK_INTERVAL=30    # Check every 30 seconds
CHECK_INTERVAL=120   # Check every 2 minutes
```

### Change Profit Threshold
```
MIN_PRICE_DIFFERENCE=0.5   # Alert on 0.5% or higher
MIN_PRICE_DIFFERENCE=2.0   # Alert on 2% or higher
```

### Add More Platforms
See `PLATFORM_INTEGRATION_GUIDE.md` for instructions on adding exchanges like:
- Kraken
- KuCoin
- Gemini
- Bitfinex

## Troubleshooting

### Bot Not Responding
1. Check if bot is running: `ps aux | grep bot.py`
2. Restart the bot
3. Check your internet connection

### No Alerts Coming
1. Check watchlist: `/watchlist`
2. Lower the profit threshold in `.env`
3. Try popular pairs: `/watch BTC ETH`

### "Could not fetch prices"
1. Check internet connection
2. Try a different symbol
3. Check platform status: `/platforms`

### Alerts Too Frequent
1. Increase profit threshold in `.env`
2. Increase check interval
3. Watch fewer cryptocurrencies

## Advanced Features

### Monitor Only When Opportunity Exists
Instead of continuous monitoring, check manually:
```
/check BTC
/check ETH
/check SOL
```

### Compare Specific Pairs
Use `/compare` for detailed analysis:
```
/compare BTC
```

## Example Trading Scenario

**Scenario: You see an arbitrage alert**

```
🚨 Arbitrage Opportunity Detected!
💰 Cryptocurrency: ETH
📊 Profit Potential: 1.5%
📉 Buy on Binance: $2,250.00
📈 Sell on Coinbase: $2,278.13
```

**Steps to take:**

1. **Verify immediately**
   ```
   /check ETH
   ```

2. **Calculate actual profit**
   - Trading fee on Binance: ~0.1%
   - Trading fee on Coinbase: ~0.5%
   - Withdrawal fee: ~$10-20
   - Total fees: ~0.6% + withdrawal
   - Net profit: 1.5% - 0.6% = 0.9% (minus withdrawal)

3. **Check if profitable**
   - If trading $1000: Gross profit = $15, Fees = ~$6-26
   - If trading $10,000: Gross profit = $150, Fees = ~$60-80
   - Higher amounts = better profit margins

4. **Execute if profitable**
   - Must have funds on both exchanges
   - Or have fast transfer capability

## Best Practices

1. ✅ Always verify prices manually before trading
2. ✅ Calculate all fees before executing
3. ✅ Start with small amounts to test
4. ✅ Keep funds on multiple exchanges for quick arbitrage
5. ✅ Monitor popular coins (BTC, ETH) for better liquidity
6. ❌ Don't chase every small opportunity
7. ❌ Don't ignore withdrawal times
8. ❌ Don't trade without verified accounts

## Getting Help

- Command help: `/help`
- Platform status: `/platforms`
- Documentation: Check `README.md`
- Integration guide: `PLATFORM_INTEGRATION_GUIDE.md`

---

**Happy Trading! 💰📈**

