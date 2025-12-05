import os

from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit("Переменные окружения не загружены, так как отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv('bot_token')
WEATHER_API_KEY = os.getenv('weather_api_key')

DEFAULT_COMMANDS = (
    ('start', "Запустить бота."),
    ('help', "Помощь по командам бота."),
    ('forecast_24_h', "Краткий прогноз на текущий момент."),
    ('forecast_4_day', "Краткий прогноз на несколько дней."),
    ('low', "Вывод самой низкой температуры за сегодняшний день."),
    ('high', "Вывод самой высокой температуры за сегодняшний день."),
    ('select_city', "Выбрать другой город."),
    ('history', "Вывод истории запросов пользователя.")
)
