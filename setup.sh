#!/bin/bash

# Crypto Arbitrage Bot Setup Script

echo "🤖 Crypto Arbitrage Bot Setup"
echo "=============================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "   Found: Python $python_version"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "   ✅ Dependencies installed successfully"
else
    echo "   ⚠️  Some dependencies may have failed. Try: pip install --user -r requirements.txt"
fi
echo ""

# Setup .env file
if [ ! -f .env ]; then
    echo "⚙️  Setting up configuration..."
    cp example_env .env
    echo "   ✅ Created .env file from example_env"
    echo ""
    echo "   ⚠️  IMPORTANT: Edit .env and add your Telegram bot token!"
    echo "   Run: nano .env"
    echo ""
else
    echo "ℹ️  .env file already exists, skipping..."
    echo ""
fi

# Check if bot token is set
if grep -q "your_bot_token_here" .env 2>/dev/null; then
    echo "⚠️  WARNING: Bot token not configured!"
    echo "   Please edit .env and add your Telegram bot token"
    echo "   Get a token from @BotFather on Telegram"
    echo ""
fi

echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Get a bot token from @BotFather on Telegram"
echo "2. Edit .env file: nano .env"
echo "3. Add your token to TELEGRAM_BOT_TOKEN"
echo "4. Run the bot: python bot.py"
echo ""
echo "For detailed instructions, see QUICK_START.md"
echo ""

