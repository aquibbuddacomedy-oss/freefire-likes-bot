
import os
import logging
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = os.environ["BOT_TOKEN"]
ADMIN_ID = int(os.environ["ADMIN_ID"])

ALLOWED_USERS = {
    ADMIN_ID,
    *[
        int(x)
        for x in os.getenv("ALLOWED_USERS", "").split(",")
        if x.strip()
    ],
}

logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id not in ALLOWED_USERS:
        await update.message.reply_text(
            "Access restricted. Contact the bot admin."
        )
        return

    await update.message.reply_text(
        "🔥 Free Fire UID Request Bot\n\n"
        "Send your Free Fire UID to submit a request.\n"
        "Use /id to see your Telegram ID."
    )


async def get_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Your Telegram ID: {update.effective_user.id}"
    )


async def receive_uid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id not in ALLOWED_USERS:
        return

    uid = update.message.text.strip()

    if not uid.isdigit() or len(uid) > 20:
        await update.message.reply_text("Please enter a valid UID.")
        return

    await context.bot.send_message(
        ADMIN_ID,
        f"New UID request!\nUID: {uid}\n"
        f"User: {user.full_name}\nTelegram ID: {user.id}"
    )

    await update.message.reply_text(
        "✅ UID request sent to admin!\n"
        "Likes are not automatically delivered."
    )


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", get_id))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_uid)
    )

    print("Bot is running!")
    app.run_polling()


async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", get_id))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, receive_uid)
    )

    print("Bot is running!")

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    try:
        await asyncio.Event().wait()
    finally:
        await app.updater.stop()
        await app.stop()
        await app.shutdown()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
