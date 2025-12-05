from loader import bot
from telebot.types import Message
from config_data.config import DEFAULT_COMMANDS
from states.user_states import UserInputState
from database import read_from_bd
from keyboards.inline.report_button import show_report_button


@bot.message_handler(commands=['help'])
def bot_help(message):
    """
    Обработчик команд, срабатывает на команду help, отправляет пользователю информационное сообщение со списком
    доступных команд.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    text = [f'/{command} - {desk}' for command, desk in DEFAULT_COMMANDS]
    bot.reply_to(message, '\n'.join(text), reply_markup=show_report_button())
    if not read_from_bd.read_user_city(message.chat.id):
        bot.set_state(message.from_user.id, UserInputState.choice_city, message.chat.id)
    else:
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
