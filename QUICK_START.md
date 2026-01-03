# Quick Start Guide 🚀

Get your Crypto Arbitrage Bot running in 5 minutes!

## Step 1: Get a Telegram Bot Token (2 minutes)

1. Open Telegram app
2. Search for `@BotFather`
3. Start a chat and send: `/newbot`
4. Follow the prompts:
   - Choose a name (e.g., "My Crypto Arbitrage Bot")
   - Choose a username (must end in 'bot', e.g., "my_arbitrage_bot")
5. Copy the token (looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

## Step 2: Install Dependencies (1 minute)

```bash
cd crypto_bot
pip install -r requirements.txt
```

If you get permission errors, try:
```bash
pip install --user -r requirements.txt
```

## Step 3: Configure the Bot (1 minute)

Create a `.env` file:

```bash
cp example_env .env
```

Edit `.env` and paste your bot token:

```env
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
CHECK_INTERVAL=60
MIN_PRICE_DIFFERENCE=1.0
```

## Step 4: Start the Bot (30 seconds)

```bash
python bot.py
```

You should see:
```
🚀 Crypto Arbitrage Bot is starting...
📊 Monitoring 3 platforms
✅ Bot is running! Press Ctrl+C to stop.
```

## Step 5: Use the Bot (30 seconds)

1. Open Telegram
2. Search for your bot username
3. Click "Start"
4. Try these commands:

```
/start          - See welcome message
/check BTC      - Check Bitcoin prices
/watch BTC ETH  - Start monitoring
```

## That's It! 🎉

Your bot is now running and monitoring cryptocurrency prices!

## What's Next?

### Try These Commands

- `/platforms` - See all available exchanges
- `/compare ETH` - Detailed Ethereum price comparison  
- `/watchlist` - See what you're monitoring
- `/help` - Full command list

### Customize Settings

Edit `.env` to change:

- `CHECK_INTERVAL` - How often to check prices (in seconds)
- `MIN_PRICE_DIFFERENCE` - Minimum profit % for alerts (default: 1.0)

### Add More Exchanges

See `PLATFORM_INTEGRATION_GUIDE.md` for instructions on adding:
- Kraken
- KuCoin
- Gemini
- And any other exchange!

## Troubleshooting

### "TELEGRAM_BOT_TOKEN not set"

Make sure `.env` file exists and has your token:
```bash
cat .env
# Should show: TELEGRAM_BOT_TOKEN=your_token_here
```

### "No module named 'telegram'"

Install dependencies:
```bash
pip install -r requirements.txt
```

### Bot doesn't respond

1. Check bot is running (you should see "Bot is running!")
2. Make sure you started a chat with your bot in Telegram
3. Try sending `/start` command

### "Price not available"

Some cryptocurrencies might not be available on all exchanges. Try popular ones:
- BTC (Bitcoin)
- ETH (Ethereum)
- SOL (Solana)
- BNB (Binance Coin)

## Running in Background

### On Linux/Mac:

```bash
nohup python bot.py > bot.log 2>&1 &
```

To stop:
```bash
pkill -f bot.py
```

### Using screen:

```bash
screen -S crypto_bot
python bot.py
# Press Ctrl+A then D to detach
# Reattach with: screen -r crypto_bot
```

### Using tmux:

```bash
tmux new -s crypto_bot
python bot.py
# Press Ctrl+B then D to detach
# Reattach with: tmux attach -t crypto_bot
```

## Need More Help?

Check the full documentation:
- `README.md` - Complete guide
- `PLATFORM_INTEGRATION_GUIDE.md` - Add new exchanges
- Or use `/help` command in the bot

---

**Enjoy your arbitrage bot! 💰**

