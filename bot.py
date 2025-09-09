import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    msg = (
        f"👤 Username: @{user.username}\n"
        f"🆔 ID: {user.id}\n"
        f"📛 First: {user.first_name}\n"
        f"🌍 Lang: {user.language_code}"
    )
    await update.message.reply_text(msg)

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.forward_from or update.effective_user
    msg = (
        f"👤 Username: @{user.username}\n"
        f"🆔 ID: {user.id}\n"
        f"📛 First: {user.first_name}\n"
        f"🌍 Lang: {user.language_code}"
    )
    await update.message.reply_text(msg)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL, echo))
    print("✅ Bot started!")
    app.run_polling()

if __name__ == "__main__":
    main()