import datetime

from loader import bot
from states.user_states import UserInputState
from database import read_from_bd
from keyboards.reply.quantity_of_days import quantity_of_days


@bot.message_handler(commands=['forecast_4_day'])
def forecast_4_day(message):
    """
    Обработчик команд, срабатывает на команду forecast_4_day, запоминает необходимые данные и переводит в состояние
    выбора интервала.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    try:
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['user_id'] = message.chat.id
            data['command'] = message.text
            data['city'] = read_from_bd.read_user_city(message.chat.id)
            data['date_time'] = datetime.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
        bot.send_message(message.from_user.id, f'{'\U0001F916'}'
                                               f'Введи количество ближайших дней, '
                                               f'для получения краткого прогноза '
                                               f'(не более 4-х дней).', reply_markup=quantity_of_days())
        bot.set_state(message.from_user.id, UserInputState.choice_interval, message.chat.id)
    except KeyError:
        bot.send_message(message.from_user.id, f'{'\U0001F916'} Критическая ошибка, бот перезапущен.')
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
