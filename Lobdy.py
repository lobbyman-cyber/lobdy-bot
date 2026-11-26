from flask import Flask
import threading
import os
app = Flask(__name__)
@app.route('/')
def home():
    return "Lobdy is alive!"
def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
threading.Thread(target=run_flask, daemon=True).start()
import telebot

TOKEN = "9177453661:AAF4mSuTryQVXT3R5HiPLpRUVCElpR9XYug"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Welcome to Lobdy Bot! 🔥\n\nSend /help to see what I can do.")

@bot.message_handler(commands=['help'])
def help(message):
    bot.reply_to(message, "Commands:\n/start - Start bot\n/help - Show help\n/hi - Say hi")

@bot.message_handler(commands=['hi'])
def hi(message):
    bot.reply_to(message, f"Hi {message.from_user.first_name}! How are you? 😊")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, f"You said: {message.text}")

print("Lobdy Bot is running...")
bot.polling()