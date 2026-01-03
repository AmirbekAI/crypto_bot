"""
Telegram bot for cryptocurrency arbitrage detection.
"""
import asyncio
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)
from telegram.constants import ParseMode

from config import TELEGRAM_BOT_TOKEN, CHECK_INTERVAL, MIN_PRICE_DIFFERENCE, DEFAULT_CRYPTOCURRENCIES
from platforms import BinancePlatform, CoinbasePlatform, CoinGeckoPlatform
from analyzer import PriceAnalyzer

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Global state
AVAILABLE_PLATFORMS = {}
MONITORING_TASKS = {}
USER_WATCHLISTS = {}
USER_LANGUAGES = {}  # Store user language preferences


def initialize_platforms():
    """Initialize all available platform adapters."""
    global AVAILABLE_PLATFORMS
    
    AVAILABLE_PLATFORMS = {
        'binance': BinancePlatform(),
        'coinbase': CoinbasePlatform(),
        'coingecko': CoinGeckoPlatform(),
    }
    
    logger.info(f"Initialized {len(AVAILABLE_PLATFORMS)} platforms: {list(AVAILABLE_PLATFORMS.keys())}")


def get_user_language(chat_id: int) -> str:
    """Get user's preferred language, default to English."""
    return USER_LANGUAGES.get(chat_id, 'en')


def set_user_language(chat_id: int, language: str) -> None:
    """Set user's preferred language."""
    USER_LANGUAGES[chat_id] = language


def get_message(key: str, chat_id: int) -> str:
    """Get localized message for user."""
    lang = get_user_language(chat_id)
    
    messages = {
        'en': {
            'welcome': (
                "🤖 <b>Welcome to Crypto Arbitrage Bot!</b>\n\n"
                "I monitor cryptocurrency prices across multiple exchanges and alert you "
                "when there are arbitrage opportunities.\n\n"
                "<b>Available Commands:</b>\n"
                "/start - Show this welcome message\n"
                "/help - Show detailed help\n"
                "/platforms - List all integrated platforms\n"
                "/check [SYMBOL] - Check prices for a cryptocurrency (e.g., /check BTC)\n"
                "/compare [SYMBOL] - Compare prices across all platforms\n"
                "/watch [SYMBOLS] - Start monitoring cryptocurrencies (e.g., /watch BTC ETH SOL)\n"
                "/unwatch - Stop monitoring\n"
                "/watchlist - Show your current watchlist\n"
                "/language - Change language / Изменить язык\n"
                "/addplatform - Instructions to add a new platform\n\n"
                "💡 <b>Quick Start:</b>\n"
                "Try: /check BTC\n"
                "Or: /watch BTC ETH"
            ),
            'help': (
                "📚 <b>Detailed Help</b>\n\n"
                "<b>Platform Integration:</b>\n"
                "The bot currently monitors these exchanges:\n"
                "• Binance\n"
                "• Coinbase\n"
                "• CoinGecko (aggregated data)\n\n"
                "<b>How It Works:</b>\n"
                "1. Use /check [SYMBOL] to get instant price comparison\n"
                "2. Use /watch [SYMBOLS] to enable continuous monitoring\n"
                "3. The bot will alert you when price differences exceed the threshold\n"
                "4. Use /unwatch to stop monitoring\n\n"
                "<b>Examples:</b>\n"
                "• /check BTC - Check Bitcoin prices\n"
                "• /compare ETH - Detailed Ethereum price comparison\n"
                "• /watch BTC ETH SOL - Monitor Bitcoin, Ethereum, and Solana\n"
                "• /watchlist - See what you're monitoring\n\n"
                "<b>Adding New Platforms:</b>\n"
                "Use /addplatform for instructions on integrating new exchanges.\n\n"
                "⚠️ <b>Note:</b> Arbitrage opportunities don't account for trading fees, "
                "withdrawal fees, or transfer times. Always verify before trading!"
            ),
            'platforms': "<b>🔌 Integrated Platforms:</b>\n\n",
            'platform_online': "✅ Online",
            'platform_offline': "❌ Offline",
            'total_platforms': "<b>Total Platforms:</b> {count}\n\n",
            'add_platform_tip': "💡 Use /addplatform to learn how to add more platforms!",
            'check_no_symbol': "Please specify a cryptocurrency symbol.\nExample: /check BTC",
            'checking_prices': "🔍 Checking {symbol} prices across all platforms...",
            'no_prices': "❌ Could not fetch prices for {symbol}. Please check the symbol and try again.",
            'no_arbitrage': "ℹ️ No arbitrage opportunities found for {symbol} (minimum profit threshold: {threshold}%)",
            'compare_no_symbol': "Please specify a cryptocurrency symbol.\nExample: /compare ETH",
            'comparing_prices': "📊 Fetching detailed comparison for {symbol}...",
            'watch_default': "No symbols specified. Monitoring default list: {symbols}",
            'watch_started': (
                "✅ Started monitoring: {symbols}\n\n"
                "⏱ Check interval: {interval} seconds\n"
                "📊 Minimum profit threshold: {threshold}%\n\n"
                "I'll notify you when arbitrage opportunities are detected!\n"
                "Use /unwatch to stop monitoring."
            ),
            'unwatch_stopped': "✅ Monitoring stopped.",
            'unwatch_none': "ℹ️ No active monitoring to stop.",
            'watchlist_active': "🟢 Active",
            'watchlist_inactive': "🔴 Inactive",
            'watchlist_title': "<b>📋 Your Watchlist ({status})</b>\n\n",
            'watchlist_cryptocurrencies': "Cryptocurrencies: {symbols}\n",
            'watchlist_interval': "Check interval: {interval} seconds\n",
            'watchlist_threshold': "Profit threshold: {threshold}%\n\n",
            'watchlist_use_unwatch': "Use /unwatch to stop monitoring.",
            'watchlist_use_watch': "Use /watch to start monitoring.",
            'watchlist_none': (
                "ℹ️ You don't have an active watchlist.\n\n"
                "Use /watch [SYMBOLS] to start monitoring.\n"
                "Example: /watch BTC ETH SOL"
            ),
            'language_choose': (
                "🌍 <b>Choose Language / Выберите язык</b>\n\n"
                "🇺🇸 English\n"
                "🇷🇺 Русский\n\n"
                "Use: /language en or /language ru"
            ),
            'language_set': "✅ Language set to {language}",
            'language_invalid': "❌ Invalid language. Use /language en or /language ru"
        },
        'ru': {
            'welcome': (
                "🤖 <b>Добро пожаловать в Crypto Arbitrage Bot!</b>\n\n"
                "Я отслеживаю цены криптовалют на различных биржах и уведомляю вас "
                "о возможностях арбитража.\n\n"
                "<b>Доступные команды:</b>\n"
                "/start - Показать приветственное сообщение\n"
                "/help - Показать подробную справку\n"
                "/platforms - Список всех интегрированных платформ\n"
                "/check [СИМВОЛ] - Проверить цены криптовалюты (например, /check BTC)\n"
                "/compare [СИМВОЛ] - Сравнить цены на всех платформах\n"
                "/watch [СИМВОЛЫ] - Начать мониторинг криптовалют (например, /watch BTC ETH SOL)\n"
                "/unwatch - Остановить мониторинг\n"
                "/watchlist - Показать ваш текущий список наблюдения\n"
                "/language - Изменить язык / Change language\n"
                "/addplatform - Инструкции по добавлению новой платформы\n\n"
                "💡 <b>Быстрый старт:</b>\n"
                "Попробуйте: /check BTC\n"
                "Или: /watch BTC ETH"
            ),
            'help': (
                "📚 <b>Подробная справка</b>\n\n"
                "<b>Интеграция платформ:</b>\n"
                "Бот в настоящее время отслеживает эти биржи:\n"
                "• Binance\n"
                "• Coinbase\n"
                "• CoinGecko (агрегированные данные)\n\n"
                "<b>Как это работает:</b>\n"
                "1. Используйте /check [СИМВОЛ] для мгновенного сравнения цен\n"
                "2. Используйте /watch [СИМВОЛЫ] для включения непрерывного мониторинга\n"
                "3. Бот уведомит вас, когда разница в ценах превысит порог\n"
                "4. Используйте /unwatch для остановки мониторинга\n\n"
                "<b>Примеры:</b>\n"
                "• /check BTC - Проверить цены Bitcoin\n"
                "• /compare ETH - Подробное сравнение цен Ethereum\n"
                "• /watch BTC ETH SOL - Мониторить Bitcoin, Ethereum и Solana\n"
                "• /watchlist - Посмотреть, что вы отслеживаете\n\n"
                "<b>Добавление новых платформ:</b>\n"
                "Используйте /addplatform для инструкций по интеграции новых бирж.\n\n"
                "⚠️ <b>Примечание:</b> Возможности арбитража не учитывают торговые комиссии, "
                "комиссии за вывод или время перевода. Всегда проверяйте перед торговлей!"
            ),
            'platforms': "<b>🔌 Интегрированные платформы:</b>\n\n",
            'platform_online': "✅ Онлайн",
            'platform_offline': "❌ Офлайн",
            'total_platforms': "<b>Всего платформ:</b> {count}\n\n",
            'add_platform_tip': "💡 Используйте /addplatform, чтобы узнать, как добавить больше платформ!",
            'check_no_symbol': "Пожалуйста, укажите символ криптовалюты.\nПример: /check BTC",
            'checking_prices': "🔍 Проверяю цены {symbol} на всех платформах...",
            'no_prices': "❌ Не удалось получить цены для {symbol}. Проверьте символ и попробуйте снова.",
            'no_arbitrage': "ℹ️ Возможности арбитража для {symbol} не найдены (минимальный порог прибыли: {threshold}%)",
            'compare_no_symbol': "Пожалуйста, укажите символ криптовалюты.\nПример: /compare ETH",
            'comparing_prices': "📊 Получаю подробное сравнение для {symbol}...",
            'watch_default': "Символы не указаны. Мониторинг списка по умолчанию: {symbols}",
            'watch_started': (
                "✅ Начат мониторинг: {symbols}\n\n"
                "⏱ Интервал проверки: {interval} секунд\n"
                "📊 Минимальный порог прибыли: {threshold}%\n\n"
                "Я уведомлю вас, когда будут обнаружены возможности арбитража!\n"
                "Используйте /unwatch для остановки мониторинга."
            ),
            'unwatch_stopped': "✅ Мониторинг остановлен.",
            'unwatch_none': "ℹ️ Нет активного мониторинга для остановки.",
            'watchlist_active': "🟢 Активен",
            'watchlist_inactive': "🔴 Неактивен",
            'watchlist_title': "<b>📋 Ваш список наблюдения ({status})</b>\n\n",
            'watchlist_cryptocurrencies': "Криптовалюты: {symbols}\n",
            'watchlist_interval': "Интервал проверки: {interval} секунд\n",
            'watchlist_threshold': "Порог прибыли: {threshold}%\n\n",
            'watchlist_use_unwatch': "Используйте /unwatch для остановки мониторинга.",
            'watchlist_use_watch': "Используйте /watch для начала мониторинга.",
            'watchlist_none': (
                "ℹ️ У вас нет активного списка наблюдения.\n\n"
                "Используйте /watch [СИМВОЛЫ] для начала мониторинга.\n"
                "Пример: /watch BTC ETH SOL"
            ),
            'language_choose': (
                "🌍 <b>Выберите язык / Choose Language</b>\n\n"
                "🇺🇸 English\n"
                "🇷🇺 Русский\n\n"
                "Используйте: /language en или /language ru"
            ),
            'language_set': "✅ Язык установлен: {language}",
            'language_invalid': "❌ Неверный язык. Используйте /language en или /language ru"
        }
    }
    
    return messages.get(lang, messages['en']).get(key, f"Missing translation: {key}")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    chat_id = update.effective_chat.id
    welcome_message = get_message('welcome', chat_id)
    await update.message.reply_text(welcome_message, parse_mode=ParseMode.HTML)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    chat_id = update.effective_chat.id
    help_text = get_message('help', chat_id)
    await update.message.reply_text(help_text, parse_mode=ParseMode.HTML)


async def platforms_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """List all integrated platforms."""
    chat_id = update.effective_chat.id
    message = get_message('platforms', chat_id)
    
    for name, platform in AVAILABLE_PLATFORMS.items():
        # Check if platform is available
        is_available = await platform.is_available()
        status = get_message('platform_online', chat_id) if is_available else get_message('platform_offline', chat_id)
        message += f"• <b>{platform.get_name()}</b> - {status}\n"
    
    message += (
        f"\n{get_message('total_platforms', chat_id).format(count=len(AVAILABLE_PLATFORMS))}"
        f"{get_message('add_platform_tip', chat_id)}"
    )
    
    await update.message.reply_text(message, parse_mode=ParseMode.HTML)


async def check_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Check prices for a specific cryptocurrency."""
    chat_id = update.effective_chat.id
    
    if not context.args:
        await update.message.reply_text(get_message('check_no_symbol', chat_id))
        return
    
    symbol = context.args[0].upper()
    
    await update.message.reply_text(get_message('checking_prices', chat_id).format(symbol=symbol))
    
    # Create analyzer
    platforms = list(AVAILABLE_PLATFORMS.values())
    analyzer = PriceAnalyzer(platforms, MIN_PRICE_DIFFERENCE)
    
    # Get prices
    price_data = await analyzer.get_all_prices(symbol, 'USDT')
    
    if not price_data:
        await update.message.reply_text(get_message('no_prices', chat_id).format(symbol=symbol))
        return
    
    # Check for arbitrage opportunities
    opportunities = analyzer.find_arbitrage_opportunities(price_data)
    
    # Send price comparison
    comparison_message = analyzer.format_price_comparison(price_data)
    await update.message.reply_text(comparison_message, parse_mode=ParseMode.HTML)
    
    # Send arbitrage alerts if found
    if opportunities:
        for opp in opportunities:
            await update.message.reply_text(opp.to_message(get_user_language(chat_id)), parse_mode=ParseMode.HTML)
    else:
        await update.message.reply_text(
            get_message('no_arbitrage', chat_id).format(symbol=symbol, threshold=MIN_PRICE_DIFFERENCE)
        )


async def compare_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Compare prices across platforms with detailed information."""
    chat_id = update.effective_chat.id
    
    if not context.args:
        await update.message.reply_text(get_message('compare_no_symbol', chat_id))
        return
    
    symbol = context.args[0].upper()
    
    await update.message.reply_text(get_message('comparing_prices', chat_id).format(symbol=symbol))
    
    # Create analyzer
    platforms = list(AVAILABLE_PLATFORMS.values())
    analyzer = PriceAnalyzer(platforms, MIN_PRICE_DIFFERENCE)
    
    # Get prices
    price_data = await analyzer.get_all_prices(symbol, 'USDT')
    
    if not price_data:
        await update.message.reply_text(get_message('no_prices', chat_id).format(symbol=symbol))
        return
    
    # Send detailed comparison
    comparison_message = analyzer.format_price_comparison(price_data)
    await update.message.reply_text(comparison_message, parse_mode=ParseMode.HTML)


async def watch_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Start monitoring cryptocurrencies for arbitrage opportunities."""
    chat_id = update.effective_chat.id
    
    if not context.args:
        symbols = DEFAULT_CRYPTOCURRENCIES
        await update.message.reply_text(
            get_message('watch_default', chat_id).format(symbols=', '.join(symbols))
        )
    else:
        symbols = [arg.upper() for arg in context.args]
    
    # Store user's watchlist
    USER_WATCHLISTS[chat_id] = symbols
    
    # Cancel existing monitoring task if any
    if chat_id in MONITORING_TASKS:
        MONITORING_TASKS[chat_id].cancel()
    
    # Start new monitoring task
    task = asyncio.create_task(monitor_prices(chat_id, symbols, context))
    MONITORING_TASKS[chat_id] = task
    
    await update.message.reply_text(
        get_message('watch_started', chat_id).format(
            symbols=', '.join(symbols),
            interval=CHECK_INTERVAL,
            threshold=MIN_PRICE_DIFFERENCE
        )
    )


async def unwatch_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Stop monitoring cryptocurrencies."""
    chat_id = update.effective_chat.id
    
    if chat_id in MONITORING_TASKS:
        MONITORING_TASKS[chat_id].cancel()
        del MONITORING_TASKS[chat_id]
        
        if chat_id in USER_WATCHLISTS:
            del USER_WATCHLISTS[chat_id]
        
        await update.message.reply_text(get_message('unwatch_stopped', chat_id))
    else:
        await update.message.reply_text(get_message('unwatch_none', chat_id))


async def watchlist_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show the user's current watchlist."""
    chat_id = update.effective_chat.id
    
    if chat_id in USER_WATCHLISTS:
        symbols = USER_WATCHLISTS[chat_id]
        is_active = chat_id in MONITORING_TASKS
        status = get_message('watchlist_active', chat_id) if is_active else get_message('watchlist_inactive', chat_id)
        
        message = (
            f"{get_message('watchlist_title', chat_id).format(status=status)}"
            f"{get_message('watchlist_cryptocurrencies', chat_id).format(symbols=', '.join(symbols))}"
            f"{get_message('watchlist_interval', chat_id).format(interval=CHECK_INTERVAL)}"
            f"{get_message('watchlist_threshold', chat_id).format(threshold=MIN_PRICE_DIFFERENCE)}"
        )
        
        if is_active:
            message += get_message('watchlist_use_unwatch', chat_id)
        else:
            message += get_message('watchlist_use_watch', chat_id)
        
        await update.message.reply_text(message, parse_mode=ParseMode.HTML)
    else:
        await update.message.reply_text(get_message('watchlist_none', chat_id))


async def language_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle language selection."""
    chat_id = update.effective_chat.id
    
    if not context.args:
        await update.message.reply_text(get_message('language_choose', chat_id), parse_mode=ParseMode.HTML)
        return
    
    language = context.args[0].lower()
    
    if language in ['en', 'ru']:
        set_user_language(chat_id, language)
        lang_name = "English" if language == 'en' else "Русский"
        await update.message.reply_text(get_message('language_set', chat_id).format(language=lang_name))
    else:
        await update.message.reply_text(get_message('language_invalid', chat_id))


async def addplatform_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show instructions for adding a new platform."""
    chat_id = update.effective_chat.id
    
    if get_user_language(chat_id) == 'ru':
        instructions = (
            "📦 <b>Как добавить новую платформу</b>\n\n"
            "<b>Метод 1: Через Telegram (Простой)</b>\n"
            "Отправьте мне детали платформы в этом формате:\n\n"
            "<code>/newplatform\n"
            "Name: KuCoin\n"
            "API URL: https://api.kucoin.com\n"
            "Symbol Format: BTC-USDT\n"
            "Price Endpoint: /api/v1/market/orderbook/level1</code>\n\n"
            "<b>Метод 2: Интеграция кода (Продвинутый)</b>\n"
            "1. Создайте новый файл: <code>platforms/yourplatform.py</code>\n"
            "2. Наследуйтесь от класса BasePlatform\n"
            "3. Реализуйте метод get_price()\n"
            "4. Добавьте вашу платформу в bot.py\n\n"
            "<b>Пример кода:</b>\n"
            "<code>from .base import BasePlatform\n\n"
            "class YourPlatform(BasePlatform):\n"
            "    BASE_URL = 'https://api.example.com'\n"
            "    \n"
            "    async def get_price(self, symbol, currency='USDT'):\n"
            "        # Реализуйте API вызов здесь\n"
            "        return price</code>\n\n"
            "📚 Полная документация: Проверьте файл README.md в директории проекта."
        )
    else:
        instructions = (
            "📦 <b>How to Add a New Platform</b>\n\n"
            "<b>Method 1: Using Telegram (Easy)</b>\n"
            "Send me the platform details in this format:\n\n"
            "<code>/newplatform\n"
            "Name: KuCoin\n"
            "API URL: https://api.kucoin.com\n"
            "Symbol Format: BTC-USDT\n"
            "Price Endpoint: /api/v1/market/orderbook/level1</code>\n\n"
            "<b>Method 2: Code Integration (Advanced)</b>\n"
            "1. Create a new file: <code>platforms/yourplatform.py</code>\n"
            "2. Inherit from BasePlatform class\n"
            "3. Implement the get_price() method\n"
            "4. Add your platform to bot.py\n\n"
            "<b>Example Code:</b>\n"
            "<code>from .base import BasePlatform\n\n"
            "class YourPlatform(BasePlatform):\n"
            "    BASE_URL = 'https://api.example.com'\n"
            "    \n"
            "    async def get_price(self, symbol, currency='USDT'):\n"
            "        # Implement API call here\n"
            "        return price</code>\n\n"
            "📚 Full documentation: Check the README.md file in the project directory."
        )
    
    await update.message.reply_text(instructions, parse_mode=ParseMode.HTML)


async def newplatform_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle new platform submission via Telegram."""
    chat_id = update.effective_chat.id
    
    if get_user_language(chat_id) == 'ru':
        message = (
            "🚧 <b>Динамическое добавление платформ</b>\n\n"
            "Эта функция позволяет добавлять платформы без изменения кода!\n\n"
            "Чтобы добавить платформу, отправьте детали в этом формате:\n\n"
            "<code>/newplatform\n"
            "Name: KuCoin\n"
            "API URL: https://api.kucoin.com\n"
            "Price Endpoint: /api/v1/market/orderbook/level1\n"
            "Symbol Format: BTC-USDT\n"
            "Price Field: data.price</code>\n\n"
            "📝 <b>Примечание:</b> Это шаблонное сообщение. Реальная реализация "
            "будет сохранять эту конфигурацию и создавать динамический адаптер.\n\n"
            "Пока используйте Метод 2 (Интеграция кода) из /addplatform"
        )
    else:
        message = (
            "🚧 <b>Dynamic Platform Addition</b>\n\n"
            "This feature allows you to add platforms without code changes!\n\n"
            "To add a platform, send the details in this format:\n\n"
            "<code>/newplatform\n"
            "Name: KuCoin\n"
            "API URL: https://api.kucoin.com\n"
            "Price Endpoint: /api/v1/market/orderbook/level1\n"
            "Symbol Format: BTC-USDT\n"
            "Price Field: data.price</code>\n\n"
            "📝 <b>Note:</b> This is a template message. The actual implementation "
            "would store this configuration and create a dynamic adapter.\n\n"
            "For now, please use Method 2 (Code Integration) from /addplatform"
        )
    
    await update.message.reply_text(message, parse_mode=ParseMode.HTML)


async def monitor_prices(chat_id: int, symbols: list, context: ContextTypes.DEFAULT_TYPE):
    """Background task to monitor prices and send alerts."""
    platforms = list(AVAILABLE_PLATFORMS.values())
    analyzer = PriceAnalyzer(platforms, MIN_PRICE_DIFFERENCE)
    
    logger.info(f"Started monitoring for chat {chat_id}: {symbols}")
    
    try:
        while True:
            for symbol in symbols:
                try:
                    # Analyze prices
                    opportunities = await analyzer.analyze_symbol(symbol, 'USDT')
                    
                    # Send alerts for opportunities
                    for opp in opportunities:
                        await context.bot.send_message(
                            chat_id=chat_id,
                            text=opp.to_message(get_user_language(chat_id)),
                            parse_mode=ParseMode.HTML
                        )
                        logger.info(f"Sent alert to {chat_id}: {opp}")
                    
                except Exception as e:
                    logger.error(f"Error monitoring {symbol} for chat {chat_id}: {e}")
            
            # Wait before next check
            await asyncio.sleep(CHECK_INTERVAL)
            
    except asyncio.CancelledError:
        logger.info(f"Monitoring stopped for chat {chat_id}")
    except Exception as e:
        logger.error(f"Error in monitoring task for chat {chat_id}: {e}")


def main() -> None:
    """Start the bot."""
    if not TELEGRAM_BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN not set. Please configure your .env file.")
        print("❌ Error: TELEGRAM_BOT_TOKEN not set.")
        print("Please create a .env file based on .env.example and add your bot token.")
        return
    
    # Initialize platforms
    initialize_platforms()
    
    # Create the Application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    
    # Register command handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("platforms", platforms_command))
    application.add_handler(CommandHandler("check", check_command))
    application.add_handler(CommandHandler("compare", compare_command))
    application.add_handler(CommandHandler("watch", watch_command))
    application.add_handler(CommandHandler("unwatch", unwatch_command))
    application.add_handler(CommandHandler("watchlist", watchlist_command))
    application.add_handler(CommandHandler("language", language_command))
    application.add_handler(CommandHandler("addplatform", addplatform_command))
    application.add_handler(CommandHandler("newplatform", newplatform_command))
    
    # Start the Bot
    logger.info("Starting Crypto Arbitrage Bot...")
    print("🚀 Crypto Arbitrage Bot is starting...")
    print(f"📊 Monitoring {len(AVAILABLE_PLATFORMS)} platforms")
    print(f"⏱ Check interval: {CHECK_INTERVAL} seconds")
    print(f"💰 Minimum profit threshold: {MIN_PRICE_DIFFERENCE}%")
    print("\n✅ Bot is running! Press Ctrl+C to stop.\n")
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()

