from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# Replace 'YOUR_TOKEN' with the API token you got from BotFather
API_TOKEN = '8225971781:AAHgsVe5TDZAMKgV1ryIJWYWgxlDKSaAkTM'

def start(update, context):
    update.message.reply_text("Hello! I am your friendly bot.")

def reply_hi(update, context):
    if 'hi' in update.message.text.lower():  # Case-insensitive check for "hi"
        update.message.reply_text("Hello")

def main():
    # Create the Updater and pass the API token
    updater = Updater(API_TOKEN, use_context=True)

    # Dispatcher to register the handlers
    dispatcher = updater.dispatcher

    # Start command handler
    dispatcher.add_handler(CommandHandler("start", start))

    # Message handler for text messages
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, reply_hi))

    # Start the bot
    updater.start_polling()

    # Run the bot until you stop it manually
    updater.idle()

if __name__ == '__main__':
    main()
