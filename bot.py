import telebot
import os

BOT_TOKEN = os.getenv('BOT_TOKEN')
OWNER_ID = int(os.getenv('OWNER_ID', 0))
STAR_PRICE = float(os.getenv('STAR_PRICE', 9.9))

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, 'Привет! 🌟\nВведите количество звёзд (от 50 до 10000):')

@bot.message_handler(func=lambda msg: msg.text and msg.text.isdigit())
def calculate_price(message):
    stars = int(message.text)
    if 50 <= stars <= 10000:
        price = stars * STAR_PRICE
        bot.send_message(message.chat.id, f'💰 Цена: {price:.2f} тенге\nОтправьте скрин или чек об оплате.')
    else:
        bot.send_message(message.chat.id, 'Введите число от 50 до 10000.')

@bot.message_handler(content_types=['photo', 'document'])
def handle_payment(message):
    bot.send_message(message.chat.id, '✅ Спасибо! Оплата отправлена на проверку.')
    bot.forward_message(OWNER_ID, message.chat.id, message.message_id)

bot.polling(none_stop=True)
