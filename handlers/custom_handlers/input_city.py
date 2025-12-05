from loader import bot
from config_data.config import DEFAULT_COMMANDS
from states.user_states import UserInputState
from utils import get_weather_info
from database import write_to_bd, read_from_bd


@bot.message_handler(state=UserInputState.choice_city)
def input_city(message):
    """
    Состояние выбора города, проверяет ввод пользователя на корректность, запоминает необходимые данные,
    отправляет пользователю сообщение с готовым ответом и создает запись в базе данных.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    user_input = message.text
    if get_weather_info.check_correct_city(user_input):
        if not read_from_bd.read_user_city(message.chat.id):
            bot.send_message(message.chat.id, f'{'\U0001F916'}Отлично, город выбран! '
                                              'Чтобы узнать список доступных команд введи /help')
            write_to_bd.add_city(message.chat.id, user_input)
            bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
        else:
            bot.send_message(message.chat.id, f'{'\U0001F916'}Хорошо, город изменён.')
            write_to_bd.add_city(message.chat.id, user_input)
            bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
    elif any(user_input[1:] in commands for commands in DEFAULT_COMMANDS):
        bot.send_message(message.from_user.id, f'{'\U0001F916'} Чтобы начать пользоваться моими функциями тебе'
                                               f' необходимо указать название города.')
    else:
        bot.send_message(message.from_user.id, f'{'\U0001F916'}Упс...Я не знаю города с таким названием. '
                                               f'Возможно, ты допустил ошибку?'
                                               f'Попробуй ещё раз написать название города.')
