from loader import bot
from states.user_states import UserInputState
from config_data.config import DEFAULT_COMMANDS


@bot.message_handler(state=UserInputState.choice_command)
def check_command(message):
    """
    Проверяет, существует ли введённая пользователем команда в списке доступных.
    """
    user_input = message.text
    if not any(user_input[1:] in commands for commands in DEFAULT_COMMANDS):
        bot.send_message(message.chat.id, f'{'\U0001F916'}Что-то пошло не так...Я не знаю такой команды. '
                                          f'Чтобы получить список доступных команд введи /help.')
