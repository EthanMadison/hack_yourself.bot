import datetime

from loader import bot
from states.user_states import UserInputState
from database import write_to_bd


@bot.message_handler(state=UserInputState.write_report)
def write_report(message):
    """
    Состояние записи сообщений об ошибках, получает сообщение от пользователя и создаёт запись в базе данных.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    user_report = message.text
    date_time_report = datetime.datetime.now().strftime('%d.%m.%Y %H:%M:%S')
    try:
        bot.send_message(message.from_user.id, f'{'\U0001F916'}Благодарю за обратную связь! '
                                               f'Информация будет передана специалистам.')
        write_to_bd.add_report(message.chat.id, date_time_report, user_report)
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
    except KeyError:
        bot.send_message(message.from_user.id, f'{'\U0001F916'}Критическая ошибка, бот перезапущен.')
        bot.set_state(message.from_user.id, UserInputState.choice_command, message.chat.id)
