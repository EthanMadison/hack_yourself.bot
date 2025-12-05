from loader import bot

from states.user_states import UserInputState


@bot.callback_query_handler(func=lambda call: call.data == 'report')
def report_callback(call):
    """
    Срабатывает на нажатие кнопки "Сообщить об ошибке", выводит сообщение с краткой инструкцией и переводит в состояние
    записи "репорта".
    """
    bot.send_message(call.message.chat.id, f'{'\U0001F916'} Если тебе удалось найти ошибку в моей работе, '
                                           'то пожалуйста, опиши проблему как можно подробнее... '
                                           'И я обязательно исправлюсь!')
    bot.set_state(call.from_user.id, UserInputState.write_report, call.message.chat.id)
