#!/bin/bash
# Fly.io Environment Setup Script for Crypto Bot

echo "========================================="
echo "Fly.io Environment Setup for Crypto Bot"
echo "========================================="
echo ""
echo "Current status:"
flyctl secrets list -a crypto-bot-dvyx9w
echo ""
echo "Required secrets that need to be set:"
echo "1. TELEGRAM_BOT_TOKEN - Your Telegram bot token from @BotFather"
echo ""
echo "Optional secrets for trading features:"
echo "2. BINANCE_API_KEY - Your Binance API key"
echo "3. BINANCE_API_SECRET - Your Binance API secret"
echo "4. COINBASE_API_KEY - Your Coinbase API key"
echo ""
echo "========================================="
echo ""

read -p "Do you want to set TELEGRAM_BOT_TOKEN now? (y/n): " -r
if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -sp "Enter your Telegram Bot Token: " telegram_token
    echo ""
    flyctl secrets set TELEGRAM_BOT_TOKEN="$telegram_token" -a crypto-bot-dvyx9w
    echo "✓ TELEGRAM_BOT_TOKEN set successfully!"
fi

echo ""
read -p "Do you want to set Binance API credentials? (y/n): " -r
if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -p "Enter your Binance API Key: " binance_key
    read -sp "Enter your Binance API Secret: " binance_secret
    echo ""
    flyctl secrets set BINANCE_API_KEY="$binance_key" BINANCE_API_SECRET="$binance_secret" -a crypto-bot-dvyx9w
    echo "✓ Binance credentials set successfully!"
fi

echo ""
read -p "Do you want to set Coinbase API key? (y/n): " -r
if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -p "Enter your Coinbase API Key: " coinbase_key
    flyctl secrets set COINBASE_API_KEY="$coinbase_key" -a crypto-bot-dvyx9w
    echo "✓ Coinbase API key set successfully!"
fi

echo ""
echo "========================================="
echo "Final secrets configuration:"
flyctl secrets list -a crypto-bot-dvyx9w
echo "========================================="
echo ""
echo "Setup complete! You can now deploy with:"
echo "  flyctl deploy -a crypto-bot-dvyx9w"

