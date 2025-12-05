import datetime

from loader import bot
from states.user_states import UserInputState
from utils import get_weather_info
from database import write_to_bd, read_from_bd


@bot.message_handler(commands=['forecast_24_h'])
def forecast_24_h(message):
    """
    Обработчик команд, срабатывает на команду forecast_24_h, запоминает необходимые данные, отправляет пользователю
    сообщение с готовым ответом и создает запись в базе данных.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    try:
        with bot.retrieve_data(message.chat.id) as data:
            data['user_id'] = message.chat.id
            data['command'] = message.text
            data['city'] = read_from_bd.read_user_city(message.chat.id)
            data['date_time'] = datetime.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
            data['interval'] = None
            data['response'] = get_weather_info.get_weather_24_h(data['city'])
        bot.send_message(message.from_user.id, data['response'])
        write_to_bd.add_query(data)
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
    except KeyError:
        bot.send_message(message.from_user.id, f'{'\U0001F916'} Критическая ошибка, бот перезапущен.')
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)

