import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")

# сюда вставь реальные ID
ADMIN_IDS = [
    5840802185,
    1176627790,
    1151014367
]

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    sender = update.effective_user.username

    for user_id in ADMIN_IDS:
        await context.bot.send_message(
            chat_id=user_id,
            text=f"Новое сообщение от @{sender}:\n\n{text}"
        )

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
