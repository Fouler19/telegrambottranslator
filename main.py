from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from deep_translator import GoogleTranslator

TOKEN = "8314477437:AAG7vMsW9omfEfyRUKtBfgNk2LJzyNbIwpA"

LANGS = {
    'en': 'Английский',
    'zh-cn': 'Китайский (упр.)',
    'hi': 'Хинди',
    'es': 'Испанский',
    'fr': 'Французский',
    'ar': 'Арабский',
    'bn': 'Бенгальский',
    'ru': 'Русский',
    'pt': 'Португальский',
    'ur': 'Урду',
    'id': 'Индонезийский',
    'de': 'Немецкий',
    'ja': 'Японский',
    'sw': 'Суахили',
    'mr': 'Маратхи',
    'te': 'Телугу',
    'tr': 'Турецкий',
    'ta': 'Тамильский',
    'vi': 'Вьетнамский',
    'ko': 'Корейский',
    'fa': 'Персидский',
    'it': 'Итальянский',
    'th': 'Тайский',
    'gu': 'Гуджарати',
    'pl': 'Польский',
    'uk': 'Украинский',
    'ml': 'Малаялам',
    'kn': 'Каннада',
    'or': 'Ория',
    'pa': 'Панджаби',
    'ro': 'Румынский',
    'my': 'Бирманский',
    'ha': 'Хауса',
    'am': 'Амхарский',
    'ne': 'Непальский',
    'si': 'Сингальский',
    'he': 'Иврит',
    'hu': 'Венгерский',
    'cs': 'Чешский',
    'sv': 'Шведский'
}

user_lang = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет. Выбери язык перевода через /setlang <код>.\n"
        "Список языков: /langs"
    )

async def langs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "\n".join(f"{code} — {name}" for code, name in LANGS.items())
    )

async def setlang(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args or context.args[0] not in LANGS:
        await update.message.reply_text("Укажи код языка из /langs")
        return
    user_lang[update.effective_user.id] = context.args[0]
    await update.message.reply_text(f"Язык перевода установлен: {LANGS[context.args[0]]}")

async def translate_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    lang = user_lang.get(update.effective_user.id)
    if not lang:
        await update.message.reply_text("Сначала выбери язык через /setlang <код>")
        return
    try:
        translated = GoogleTranslator(source='auto', target=lang).translate(update.message.text)
        await update.message.reply_text(translated)
    except Exception as e:
        await update.message.reply_text(f"Ошибка: {e}")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("langs", langs))
    app.add_handler(CommandHandler("setlang", setlang))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_message))
    app.run_polling()

if __name__ == "__main__":
    main()
