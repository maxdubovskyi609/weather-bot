import requests
from dotenv import load_dotenv
import os
import telebot

load_dotenv()


API_KEY = os.getenv("API_KEY")
BOT_TOKEN = os.getenv('BOT_TOKEN')

def advice(temp):
    if temp < 0:
        return "Дуже холодно"
    elif  temp < 15:
        return "Одягни куртку"
    elif temp < 25:
        return "Комфортна погода"
    else:
        return "Спекотно"


if API_KEY is None or BOT_TOKEN is None:
    raise ValueError("API_KEY або BOT_TOKEN не знайдено у файлі .env")

bot = telebot.TeleBot(BOT_TOKEN)
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = telebot.types.KeyboardButton('Дивитись погоду')
    btn2 = telebot.types.KeyboardButton('Історія')
    markup.add(btn1, btn2)
    bot.reply_to(message, 
             'Привіт!\n'
             'Я телеграм-бот, який може показати погоду у будь-якому місці, а також показати твою історію переглядів.\n', reply_markup = markup)
@bot.message_handler(func=lambda message: message.text == 'Дивитись погоду')

def ask_city(message):
    msg = bot.reply_to(message, '🏙️ Введіть назву міста')
    bot.register_next_step_handler(msg, get_weather)
    
def get_weather(message):
    if message.text == 'Історія':
        read_history(message)
        return
        
    elif message.text == 'Дивитись погоду':
        ask_city(message)
        return
    city = message.text
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ua"
    response = requests.get(url)
    data = response.json()
    if data["cod"] == 200:
        temperature = data['main']['temp']
        feels_like = data['main']['feels_like']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        advice1 = advice(temperature)
        bot.reply_to( 
            message,
            f"🌍 Місто: {city.title()}\n"
            f"🌡️ Температура: {temperature}°C\n"
            f"🤗 Відчувається як: {feels_like}°C\n"
            f"☁️ Опис: {description}\n"
            f"💧 Вологість: {humidity}%\n"
            f"💨 Швидкість вітру: {wind_speed} м/с\n\n"
            f"💡 Висновок: {advice1}")
        with open('history.txt', "a", encoding="utf-8") as file:
            file.write(f"🌍 {city.title()} | 🌡️ {temperature}°C | ☁️ {description}\n")
    else:
        bot.reply_to(message, '❌ Місто не знайдено.\nПеревірте правильність написання та спробуйте ще раз.')
    
@bot.message_handler(func=lambda message: message.text == 'Історія')
def read_history(message):
    if not os.path.exists("history.txt"):
        bot.reply_to(message, "📭 Історія порожня.")
        return
    with open('history.txt', 'r', encoding="utf-8") as file:
        file1 = file.read()
        if not file1:
            bot.reply_to(message, '📭 Історія порожня')
        else:
            bot.reply_to(message, file1)

    
bot.polling()