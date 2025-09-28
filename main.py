from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
    ConversationHandler,
)
import os
from dotenv import load_dotenv
from utils import generate_hash

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

# Conversation states
WAITING_FOR_TEXT = 1


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hey! I’m alive. Use /help if you’re lost.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "I can do very little. Try saying hi! Or use /hash to test hashing."
    )


# /hash command entry
async def hash_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Send me some text and I’ll generate a hash for it!"
    )
    return WAITING_FOR_TEXT


# Receive the text, generate hash
async def process_hash(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    result = generate_hash(user_text)
    await update.message.reply_text(f"Here’s your hash: {result}")
    return ConversationHandler.END


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()
    if "hi" in msg:
        await update.message.reply_text("Hello there!")
    else:
        await update.message.reply_text("I don't know what that means yet 🤖")


def main():
    app = Application.builder().token(TOKEN).build()

    # Simple commands
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    # Conversation handler for /hash
    hash_conv = ConversationHandler(
        entry_points=[CommandHandler("hash", hash_command)],
        states={
            WAITING_FOR_TEXT: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, process_hash)
            ]
        },
        fallbacks=[],
    )
    app.add_handler(hash_conv)

    # Default text handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    app.run_polling()


if __name__ == "__main__":
    print("Server started !!")
    main()
