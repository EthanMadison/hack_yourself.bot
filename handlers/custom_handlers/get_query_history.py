from loader import bot
from database import read_from_bd

@bot.message_handler(commands=['history'])
def get_query_history(message):
    """
    Обработчик команд, срабатывает на команду history, получает данные о запросах пользователя из базы данных и
    отправляет пользователю сообщение с готовым результатом.

    Параметры:
        message (): - принятое от пользователя сообщение, которое передаётся функции для обработки.
    """
    query_history = read_from_bd.read_user_queries(message.chat.id)
    if query_history:
        for item in query_history:
            if item[6] is None:
                bot.send_message(message.from_user.id, f'Дата и время запроса: {item[4]}\n'
                                                       f'Команда: {item[2]}\nВыбранный город: {item[3]}\n')
            elif item[6]:
                bot.send_message(message.from_user.id, f'Дата и время запроса: {item[4]}\n'
                                                       f'Команда: {item[2]}\nВыбранный город: {item[3]}\n'
                                                       f'Количество дней: {item[6]}')
    else:
        bot.send_message(message.from_user.id, f'{'\U0001F916'}Список запросов пока пуст.')
