import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")  # Render'dagi environment variable orqali token olinadi
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Assalomu alaykum! Bot muvaffaqiyatli ishlayapti ✅")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()
