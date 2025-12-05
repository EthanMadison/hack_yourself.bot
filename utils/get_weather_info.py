import json
import requests
import datetime

from config_data import config


def check_correct_city(user_city):
    """
    Проверяет название города на корректность.

    Параметры:
        user_city (str): - название города, введённое пользователем.
    Возвращает:
        True (bool): - в случае, если город с таким названием существует;
        False (bool): - в случае, если город с таким названием не существует.
    """
    response = requests.get(
        f'https://api.openweathermap.org/data/2.5/weather?q={user_city}&appid={config.WEATHER_API_KEY}')
    if response.status_code == 200:
        return True
    else:
        return False


def get_weather_24_h(user_city):
    """
    Получает сведения с сайта https://openweathermap.org/ о погодных условиях в выбранном пользователем городе за сутки.

    Параметры:
        user_city (str): - название города, введённое пользователем.
    Возвращает:
        result (str): - ответ, сформированный на основе полученной информации.
    """
    response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={user_city}'
                       f'&appid={config.WEATHER_API_KEY}&units=metric&lang=ru')
    data = json.loads(response.text)
    weather_event = data['weather'][0]['main']
    emoji = ''
    if weather_event == 'Thunderstorm':
        emoji = '\U000026C8'
    elif weather_event == 'Drizzle':
        emoji = '\U0001F4A6'
    elif weather_event == 'Rain':
        emoji = '\U0001F327'
    elif weather_event == 'Snow':
        emoji = '\U0001F328'
    elif weather_event == 'Clear':
        emoji = '\U00002600'
    elif weather_event == 'Clouds':
        emoji = '\U00002601'
    elif weather_event == 'Mist' or weather_event == 'Haze' or weather_event == 'Fog':
        emoji = '\U0001F32B'
    elif weather_event == 'Dust' or weather_event == 'Sand' or weather_event == 'Ash' or weather_event == 'Smoke':
        emoji = '\U0001F4A8'
    elif weather_event == 'Squall' or weather_event == 'Tornado':
        emoji = '\U0001F32A'
    result = (f'{emoji}Сейчас на улицах города {user_city} {data['weather'][0]['description']}.\n'
            f'\U0001F321 Температура воздуха {round(data["main"]["temp"])}{(chr(176))}С, '
            f'ощущается как {round(data["main"]["feels_like"])}{(chr(176))}С\n'
            f'\U0001F300 Атмосферное давление составляет {data["main"]["pressure"]} мм рт.ст.\n'
            f'\U0001F4A7 Влажность воздуха {data["main"]["humidity"]}%\n'
            f'\U0001F32C Порывы ветра достигают {round(data["wind"]['speed'])} м/с.')
    return result


def get_min_temp(user_city):
    """
    Получает сведения с сайта https://openweathermap.org/ о минимальной температуре на текущий день
    в выбранном пользователем городе.

    Параметры:
        user_city (str): - название города, введённое пользователем.
    Возвращает:
        result (str): - ответ, сформированный на основе полученной информации.
    """
    response = requests.get(
        f'https://api.openweathermap.org/data/2.5/weather?q={user_city}'
        f'&appid={config.WEATHER_API_KEY}&units=metric&lang=ru')
    data = json.loads(response.text)
    result = f'Сегодня температура опустится до {round(data['main']['temp_min'])}{(chr(176))}С\U0001F321'
    return result


def get_max_temp(user_city):
    """
    Получает сведения с сайта https://openweathermap.org/ о максимальной температуре на текущий день
    в выбранном пользователем городе.

    Параметры:
        user_city (str): - название города, введённое пользователем.
    Возвращает:
        result (str): - ответ, сформированный на основе полученной информации.
    """
    response = requests.get(
        f'https://api.openweathermap.org/data/2.5/weather?q={user_city}'
        f'&appid={config.WEATHER_API_KEY}&units=metric&lang=ru')
    data = json.loads(response.text)
    result = (f'Сегодня максимальная температура достигнет отметки в '
            f'{round(data['main']['temp_max'])}{(chr(176))}С\U0001F321')
    return result


def get_weather_4_day(user_city, user_interval):
    """
    Получает сведения с сайта https://openweathermap.org/ о погодных условиях на определённое пользователем
    количество дней в выбранном городе.

    Параметры:
        user_city (str): - название города, введённое пользователем;
        user_interval (int): - количество дней.
    Возвращает:
        result (str): - ответ, сформированный на основе полученной информации.
    """
    res = requests.get(f'https://api.openweathermap.org/data/2.5/forecast?q={user_city}'
                       f'&appid={config.WEATHER_API_KEY}&units=metric&lang=ru')
    data = json.loads(res.text)
    date = str(datetime.datetime.now() + datetime.timedelta(days=1))[8:10]
    result = ''
    min_temps = []
    max_temps = []
    list_events = []
    for item in data['list']:
        if item['dt_txt'][8:10] == str(datetime.datetime.now())[8:10]:
            continue
        else:
            if date == item['dt_txt'][8:10]:
                min_temps.append(item['main']['temp_min'])
                max_temps.append(item['main']['temp_max'])
                list_events.append(item['weather'][0]['main'])
            else:
                if 'Thunderstorm' in list_events or 'Drizzle' in list_events or 'Rain' in list_events:
                    weather_event = 'Ожидаются осадки в виде дождя. \U0001F327'
                elif 'Snow' in list_events:
                    weather_event = 'Ожидаются осадки в виде снега. \U0001F328'
                else:
                    weather_event = 'Осадков не ожидается.'
                result += (f'\U0001F4C6{date}.{item['dt_txt'][5:7]}.{item['dt_txt'][:4]} - '
                           f'минимальная температура опустится до {round(min(min_temps))}{(chr(176))}С, '
                           f'максимальная температура достигнет {round(max(max_temps))}{(chr(176))}С. \U0001F321\n'
                           f'{weather_event}\n\n')
                min_temps.clear()
                max_temps.clear()
                list_events.clear()
                user_interval -= 1
                if user_interval != 0:
                    date = item['dt_txt'][8:10]
                    min_temps.append(item['main']['temp_min'])
                    max_temps.append(item['main']['temp_max'])
                    list_events.append(item['weather'][0]['main'])
                else:
                    break
    return result
