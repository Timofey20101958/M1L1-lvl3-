from config import api_token
from main import Car
from main import car_facts
import telebot
import random

bot = telebot.TeleBot(api_token)


# Handle '/start' and '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Привет, ятест бот, который что-то знает!\
""")

@bot.message_handler(commands=['car_fact'])
def car_fact(message):
    fact = random.choice(car_facts)
    bot.reply_to(message, (fact))
@bot.message_handler(commands=['car'])
def create_car(message):
    car = Car()
    bot.reply_to(message, "Вы создали автомобиль:" + car.info())

# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()