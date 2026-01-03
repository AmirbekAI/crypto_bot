# Russian Language Support 🇷🇺

Your Crypto Arbitrage Bot now supports both English and Russian languages!

## How to Use Russian Language

### 1. Change Language
```
/language ru
```
This will switch the bot to Russian for all messages.

### 2. Switch Back to English
```
/language en
```

### 3. See Language Options
```
/language
```
Shows available languages and instructions.

## Russian Commands

All commands work the same way, but responses will be in Russian:

| Command | Russian Response |
|---------|------------------|
| `/start` | Приветственное сообщение на русском |
| `/help` | Подробная справка на русском |
| `/platforms` | Список платформ на русском |
| `/check BTC` | Цены Bitcoin на русском |
| `/watch BTC ETH` | Мониторинг на русском |
| `/watchlist` | Список наблюдения на русском |

## Example Russian Messages

### Welcome Message (Russian)
```
🤖 Добро пожаловать в Crypto Arbitrage Bot!

Я отслеживаю цены криптовалют на различных биржах и уведомляю вас о возможностях арбитража.

Доступные команды:
/start - Показать приветственное сообщение
/help - Показать подробную справку
/platforms - Список всех интегрированных платформ
/check [СИМВОЛ] - Проверить цены криптовалюты
/compare [СИМВОЛ] - Сравнить цены на всех платформах
/watch [СИМВОЛЫ] - Начать мониторинг криптовалют
/unwatch - Остановить мониторинг
/watchlist - Показать ваш текущий список наблюдения
/language - Изменить язык / Change language
/addplatform - Инструкции по добавлению новой платформы

💡 Быстрый старт:
Попробуйте: /check BTC
Или: /watch BTC ETH
```

### Arbitrage Alert (Russian)
```
🚨 Обнаружена возможность арбитража!

💰 Криптовалюта: BTC
📊 Потенциальная прибыль: 1.25%

📉 Купить на Binance: $43,250.00
📈 Продать на Coinbase: $43,390.00

💵 Разница в цене: $140.00
```

### Platform Status (Russian)
```
🔌 Интегрированные платформы:

• Binance - ✅ Онлайн
• Coinbase - ✅ Онлайн
• CoinGecko - ✅ Онлайн

Всего платформ: 3

💡 Используйте /addplatform, чтобы узнать, как добавить больше платформ!
```

## Language Persistence

- Each user's language preference is saved
- The bot remembers your language choice
- You can switch languages anytime
- Default language is English

## Technical Details

### Supported Languages
- 🇺🇸 **English** (en) - Default
- 🇷🇺 **Russian** (ru) - Full translation

### Translation Coverage
- ✅ All bot commands and responses
- ✅ Error messages
- ✅ Arbitrage opportunity alerts
- ✅ Platform status messages
- ✅ Help and documentation
- ✅ Watchlist management

### Adding More Languages

To add more languages (e.g., Spanish, French):

1. **Add language to bot.py** in the `get_message()` function
2. **Add translations** for all message keys
3. **Update language command** to include new options
4. **Test thoroughly** with all commands

Example for Spanish:
```python
'es': {
    'welcome': "🤖 <b>¡Bienvenido al Bot de Arbitraje Crypto!</b>\n\n...",
    'help': "📚 <b>Ayuda Detallada</b>\n\n...",
    # ... more translations
}
```

## Quick Test

1. **Start the bot**: `python bot.py`
2. **Open Telegram** and find your bot
3. **Send**: `/language ru`
4. **Try commands**: `/start`, `/check BTC`, `/help`
5. **Switch back**: `/language en`

## Troubleshooting

### Language Not Changing
- Make sure you're using the correct command: `/language ru`
- Check that the bot is running: `ps aux | grep bot.py`
- Restart the bot if needed

### Missing Translations
- Default fallback is English
- Check bot logs for any errors
- All core functionality works in both languages

### Bot Not Responding
- Verify bot token is correct in `.env`
- Check internet connection
- Restart the bot process

## Features in Both Languages

### Core Functionality
- ✅ Price monitoring across exchanges
- ✅ Arbitrage opportunity detection
- ✅ Real-time alerts
- ✅ Platform integration
- ✅ Customizable thresholds

### User Interface
- ✅ Intuitive commands
- ✅ Rich message formatting
- ✅ Emoji support
- ✅ Error handling
- ✅ Help system

### Advanced Features
- ✅ Background monitoring
- ✅ Watchlist management
- ✅ Platform status checking
- ✅ Language switching
- ✅ Easy platform integration

---

**Your bot now speaks Russian! 🇷🇺**

Try it out: `/language ru` then `/start`
