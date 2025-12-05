from loader import bot
from telebot.types import ReplyKeyboardRemove
from states.user_states import UserInputState
from utils import get_weather_info
from database import write_to_bd

@bot.message_handler(state=UserInputState.choice_interval)
def get_interval(message):
    """
    Состояние выбора интервала, проверяет ввод пользователя на корректность, запоминает необходимые данные,
    отправляет пользователю сообщение с готовым ответом и создает запись в базе данных.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    if message.text.isdigit() and 1 <= int(message.text) <= 4:
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['interval'] = int(message.text)
            data['response'] = get_weather_info.get_weather_4_day(data['city'], data['interval'])
        bot.send_message(message.from_user.id, data['response'], reply_markup=ReplyKeyboardRemove())
        write_to_bd.add_query(data)
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
    else:
        bot.send_message(message.from_user.id, f'{'\U0001F916'}Оу...Кажется ошибочка вышла. '
                                               f'Введи число от 1-го до 4-х.')
