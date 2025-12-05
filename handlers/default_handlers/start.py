from loader import bot
from states.user_states import UserInputState
from database import write_to_bd


@bot.message_handler(commands=['start'])
def start(message):
    """
    Обработчик команд, срабатывает на команду start, выводит приветственное сообщение с краткой инструкцией
    и создает запись в базе данных.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    if write_to_bd.add_user(message.chat.id, message.from_user.username, message.from_user.full_name):
        bot.send_message(message.from_user.id, f'{'\U0001F916'}Привет, {message.from_user.full_name}!\nЯ бот-синоптик, '
                                               f'Чтобы начать пользоваться моими возможностями укажи интересующий '
                                               f'тебя город.')
        bot.set_state(message.from_user.id, UserInputState.choice_city, message.chat.id)
    else:
        bot.send_message(message.chat.id, f'{'\U0001F916'}Бот-синоптик, к твоим услугам!'
                                          f'Чтобы ознакомиться с моими возможностями введи команду /help')
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
