from loader import bot
from states.user_states import UserInputState


@bot.message_handler(commands=['select_city'])
def select_city(message):
    """
    Обработчик команд, срабатывает на команду select_city и переводит пользователя в состояние выбора города.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    bot.send_message(message.from_user.id,
                     f'{'\U0001F916'}Напиши, пожалуйста, название города.')
    bot.set_state(message.from_user.id, UserInputState.choice_city, message.chat.id)
