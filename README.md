# Weather Telegram Bot

A Telegram bot that provides current weather information for any city using the OpenWeather API.

## Features

- 🌍 Get the current weather for any city.
- 🌡️ Displays temperature and "feels like" temperature.
- ☁️ Shows weather description.
- 💧 Displays humidity.
- 💨 Shows wind speed.
- 💡 Gives a simple weather recommendation based on the temperature.
- 📜 Saves search history and allows users to view it.
- 🔒 Uses a `.env` file to securely store API keys and bot tokens.

## Technologies

- Python 3
- pyTelegramBotAPI
- requests
- python-dotenv
- OpenWeather API

## Installation

1. Clone the repository.

```bash
git clone https://github.com/maxdubovskyi609/weather-bot.git
cd weather-bot
```

2. Install the required dependencies.

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project folder.

```env
BOT_TOKEN=your_telegram_bot_token
API_KEY=your_openweather_api_key
```

## Usage

Run the bot:

```bash
python weather_app.py
```

Then open Telegram, start your bot, and use the provided menu to:
- 🌤️ Check the weather
- 📜 View search history

## Screenshot

![Weather Telegram Bot](images/photo.jpg)

## Author

**Max Dubovskyi**