<h1 align="center">hack_yourself.bot

[![Telegram URL](https://www.dampftbeidir.de/mediafiles/tpl/icon-telegram.png)](https://t.me/hack_yourself_test_bot) 
</h1>

***

## Краткое описание

[Телеграмм бот](https://t.me/hack_yourself_test_bot) позволяет получить краткую информацию о погодных условиях в выбранном пользователем городе.
<br> Пользователь с помощью специальных команд бота может выполнить следующие действия (получить следующую информацию): <br/>
- Получить информацию о самой низкой температуре в выбранном городе (**команда /low**). 
- Получить информацию о самой высокой температуре в выбранном городе (**команда /high**).
- Получить краткий прогноз на текущий момент в выбранном городе (**команда /forecast_24_h**).
- Получить краткий прогноз на несколько дней (до 4-х) в выбранном городе (**команда /forecast_4_day**).
- Изменить выбранный город (**команда /select_city**).
- История запросов пользователя (последние 5) (**команда /history**)



**Для разработки и функционирования проекта используется открытый API [OpenWeather](https://openweathermap.org/).**

***

## 📁 Структура проекта

```text
.
├─ config_data/
│  ├─ __init__.py                   # импорт модулей
│  └─ config.py                     # загрузка переменных окружения и стандартных команд
│
├─ database/                
│  ├─ __init__.py                   # импорт модулей
│  ├─ read_from_bd                  # чтения данных из бд
│  └─ write_to_bd                   # создание и запись данных в бд
│
├─ handlers/
│  ├─ callback_handlers/            
│     ├─ __init__.py                # импорт модулей
│     └─ report_callback.py         # хэндлер для отправки репортов
│  ├─ custom_handlers/           
│     ├─ __init__.py                # импорт модулей
│     ├─ check_command.py           # состояние, ожидает ввод команды и проверяет существование команд
│     ├─ forecast_4_day.py          # хэндлер, срабатывает на команду /forecast_4_day
│     ├─ forecast_24_h.py           # хэндлер, срабатывает на команду /forecast_24_h
│     ├─ get_high_temp.py           # хэндлер, срабатывает на команду /high
│     ├─ get_interval.py            # состояние, ожидает ввода количества дней
│     ├─ get_low_temp.py            # хэндлер, срабатывает на команду /low
│     ├─ get_query_history.py       # хэндлер, срабатывает на команду /history
│     ├─ input_city.py              # состояние, ождиает ввод названия города
│     └─ select_city.py             # хэндлер, срабатывает на команду /select_city
│  ├─ default_handlers/
│     ├─ __init__.py                # импорт модулей
│     ├─ help.py                    # хэндлер, срабатывает на команду /help
│     ├─ report.py                  # состояние, ожидает ввода сообщения об ошибке
│     └─ start.py                   # хэндлер, срабатывает на команду /start
│  └─ __init__.py                   # импорт модулей
│
├─ keyboards/
│  ├─ inline/
│     ├─ __init__.py                # импорт модулей
│     └─ report_button.py           # создание инлайн кнопки для отправки репорта
│  ├─ reply/
│     ├─ __init__.py                # импорт модулей
│     └─ quantity_of_days.py        # создание реплай клавиатуры для выбора количества дней
│  └─ __init__.py                   # импорт модулей
│               
├─ states/                
│  ├─ __init__.py                   # импорт модулей         
│  └─ user_states.py                # состояния пользователя
│
├─ utils/
│  ├─ __init__.py                   # импорт модулей
│  ├─ get_weather_info.py           # получение данных о погодных условиях через API
│  └─ set_bot_commands.py           # отображение стандартных команд бота
│
├─ loader.py                        # загрузка бота
├─ main.py                          # точка входа
├─ README.md                        # этот файл
└─ requirements.txt                 # зависимости
            
```

---

## Описание работы команд

### Команда /start

После ввода команды: 
выводится приветственное сообщение пользователю и кратко описывается функционал бота.

### Команда /help

После ввода команды: 
выводится список всех команд с кратким описанием выполняемых функций.


### Команда /low

После ввода команды у пользователя запрашивается названия города, затем выводится минимальная температура в выбранном пользователем городе.

Запрос c параметрами: https://api.openweathermap.org/data/2.5/weather?q=london&appid=65f8ff126017e33e4bf6289f9612f3ea&units=metric&lang=ru

Пример ответа запроса: 

```console
{
  "coord": {
    "lon": -0.1257,
    "lat": 51.5085
  },
  "weather": [
    {
      "id": 500,
      "main": "Rain",
      "description": "light rain",
      "icon": "10d"
    }
  ],
  "base": "stations",
  "main": {
    "temp": 283.43,
    "feels_like": 282.6,
    "temp_min": 282.35,
    "temp_max": 284.96,
    "pressure": 1008,
    "humidity": 80
  },
  "visibility": 9000,
  "wind": {
    "speed": 9.26,
    "deg": 240,
    "gust": 14.4
  },
  "rain": {
    "1h": 0.12
  },
  "clouds": {
    "all": 75
  },
  "dt": 1712666151,
  "sys": {
    "type": 2,
    "id": 2075535,
    "country": "GB",
    "sunrise": 1712639816,
    "sunset": 1712688396
  },
  "timezone": 3600,
  "id": 2643743,
  "name": "London",
  "cod": 200
}
```
### Команда /high

После ввода команды у пользователя запрашивается названия города, затем выводится максимальная температура в выбранном пользователем городе.

Запрос c параметрами: https://api.openweathermap.org/data/2.5/weather?q=seattle&appid=65f8ff126017e33e4bf6289f9612f3ea&units=metric&lang=ru

Пример ответа запроса: 

```console
{
  "coord": {
    "lon": -122.3321,
    "lat": 47.6062
  },
  "weather": [
    {
      "id": 804,
      "main": "Clouds",
      "description": "overcast clouds",
      "icon": "04n"
    }
  ],
  "base": "stations",
  "main": {
    "temp": 282.35,
    "feels_like": 279.49,
    "temp_min": 281.05,
    "temp_max": 283.49,
    "pressure": 1020,
    "humidity": 91
  },
  "visibility": 10000,
  "wind": {
    "speed": 5.66,
    "deg": 210,
    "gust": 10.29
  },
  "clouds": {
    "all": 100
  },
  "dt": 1712666368,
  "sys": {
    "type": 2,
    "id": 2041694,
    "country": "US",
    "sunrise": 1712669439,
    "sunset": 1712717421
  },
  "timezone": -25200,
  "id": 5809844,
  "name": "Seattle",
  "cod": 200
}
```
### Команда /forecast_24_h

После ввода команды у пользователя запрашивается город, затем выводится краткая информация о погодных условиях на данный момент в выбранном городе (температура воздуха, атмосферное давление, влажность воздуха, скорость ветра).

Запрос c параметрами: https://api.openweathermap.org/data/2.5/weather?q=peru&appid=65f8ff126017e33e4bf6289f9612f3ea&units=metric&lang=ru

Пример ответа запроса: 

```console
{
  "coord": {
    "lon": -86.0689,
    "lat": 40.7537
  },
  "weather": [
    {
      "id": 800,
      "main": "Clear",
      "description": "clear sky",
      "icon": "01d"
    }
  ],
  "base": "stations",
  "main": {
    "temp": 286.5,
    "feels_like": 286.16,
    "temp_min": 285.31,
    "temp_max": 288.59,
    "pressure": 1013,
    "humidity": 87
  },
  "visibility": 10000,
  "wind": {
    "speed": 4.12,
    "deg": 210
  },
  "clouds": {
    "all": 0
  },
  "dt": 1712667076,
  "sys": {
    "type": 2,
    "id": 2010161,
    "country": "US",
    "sunrise": 1712661228,
    "sunset": 1712708229
  },
  "timezone": -14400,
  "id": 4924733,
  "name": "Peru",
  "cod": 200
}
```

### Команда /forecast_4_day

После ввода команды у пользователя запрашивается город, затем запрашивается количество дней (до 4-х) для вывода краткой информации о погодных условиях в эти дни(минимальная температура, максимальная температура, наличие осадков).

Запрос c параметрами: https://api.openweathermap.org/data/2.5/weather?q=moscow&appid=65f8ff126017e33e4bf6289f9612f3ea&units=metric&lang=ru

Пример ответа запроса: 

```console
{
  "cod": "200",
  "message": 0,
  "cnt": 40,
  "list": [
    {
      "dt": 1712674800,
      "main": {
        "temp": 289.65,
        "feels_like": 289.11,
        "temp_min": 289.31,
        "temp_max": 289.65,
        "pressure": 1017,
        "sea_level": 1017,
        "grnd_level": 997,
        "humidity": 67,
        "temp_kf": 0.34
      },
      "weather": [
        {
          "id": 804,
          "main": "Clouds",
          "description": "overcast clouds",
          "icon": "04d"
        }
      ],
      "clouds": {
        "all": 89
      },
      "wind": {
        "speed": 1.93,
        "deg": 107,
        "gust": 2.77
      },
      "visibility": 10000,
      "pop": 0.08,
      "sys": {
        "pod": "d"
      },
      "dt_txt": "2024-04-09 15:00:00"
    }
```

### Команда /select_city

После ввода команды у пользователя запрашивается название города.

### Команда /history

После ввода команды выводится история последних пяти запросов пользователя.


## Описание внешнего вида и UI
Окно Telegram-бота при запущенном Python-скрипте принимает следующие команды:
- /start - Запустить бота
- /help — Помощь по командам бота
- /low — Вывод самой низкой температуры за сегодняшний день.
- /high — Вывод самой высокой температуры за сегодняшний день.
- /forecast_24_h — Краткий прогноз на текущий момент.
- /forecast_4_day — Краткий прогноз на несколько дней.
- /select_city — Выбор другого города.
- /history — Вывод истории запросов пользователя.
- кнопка "Сообщить об ошибке" — отправка сведений об ошибках и недочётах.

***

##  Установка и запуск

### 1. Клонировать / распаковать проект

```bash
  cd hack_yourself.bot
```

### 2. Создать виртуальное окружение и установить зависимости

```bash
  python -m venv .venv
  
  # Windows:
  .venv\Scripts\activate
  
  # Linux / macOS:
  source .venv/bin/activate

  pip install -r requirements.txt
```

### 3. Запуск приложения
  Создайте файл '.env' и добавьте в него переменные окружения, следующего вида:
```
    BOT_TOKEN = "Ваш бот-токен"
    WEATHER_API_KEY = "Ваш OpenWeather API key
```

```bash
    python main.py
```


## В разработке использованы следующие библиотеки:

loguru==0.7.3<br>
peewee==3.17.8<br>
pyTelegramBotAPI==4.26.0<br>
python-dotenv==1.0.1<br>
requests==2.32.3<br>
telebot==0.0.5<br>

