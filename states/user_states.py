from telebot.handler_backends import State, StatesGroup


class UserInputState(StatesGroup):
    choice_command = State() # состояние выбора команды.
    choice_city = State() # состояние выбора города.
    choice_interval = State() # состояние выбора количества дней.
    write_report = State() # состояние ввода сообщений об ошибках.
