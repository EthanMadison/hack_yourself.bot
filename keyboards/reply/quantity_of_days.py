from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def quantity_of_days():
    """
    Создаёт экранную клавиатуру с 4-мя кнопками, обозначающими количество дней.
    """
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    btn1 = KeyboardButton('1')
    btn2 = KeyboardButton('2')
    btn3 = KeyboardButton('3')
    btn4 = KeyboardButton('4')
    keyboard.add(btn1, btn2)
    keyboard.add(btn3, btn4)
    return keyboard
