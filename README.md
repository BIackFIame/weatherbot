# Weather Notification Bot

A Russian-language Telegram bot for daily weather updates. Send a city name for a one-off forecast or schedule several notifications. Each forecast covers the next eight three-hour intervals from OpenWeather.

## Start with Docker Compose

Get a Telegram token from [@BotFather](https://t.me/BotFather) and an [OpenWeather API key](https://openweathermap.org/forecast5) with access to the 5 day / 3 hour forecast.

```sh
git clone https://github.com/BIackFIame/weatherbot.git
cd weatherbot
cp .env.example .env
```

Set `TELEGRAM_TOKEN` and `WEATHER_API_KEY` in `.env`. Compose supplies the PostgreSQL connection string and stores notifications in the `db_data` volume.

```sh
docker compose up -d --build
docker compose logs -f bot
```

## Try it in Telegram

Send `/start`, then `Москва`. You should see temperatures in °C and weather descriptions in Russian. Send `/set 09:30, Москва` and check `/list` for the new entry.

**Notification times use Moscow time (UTC+3).** The timestamps in forecast rows come from OpenWeather in UTC. The bot caches weather responses for ten minutes.

| Command | Action |
| --- | --- |
| `/help` | Show instructions |
| `/set 09:30, Минск` | Schedule a daily notification |
| `/list` | Show saved notifications |
| `/edit` | Choose an entry and update its time or city |
| `/delete` | Choose one entry to remove |
| `/clear` | Remove all your notifications |
| `/forecast` | Select a city for a forecast |

## Local development

Use Python 3.11 in a virtual environment. The [input parsing tests](test_handlers.py) run without API keys or a database.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
```

To run the bot locally, add `DATABASE_URL` for a running PostgreSQL instance to `.env` and run `python bot.py`. The process creates its tables at startup.

## License

[Custom non-commercial license](LICENSE) © 2024 BIackFIame. For commercial use, contact help.of.project.s@gmail.com.
