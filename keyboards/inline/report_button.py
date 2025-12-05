from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def show_report_button():
    """
    Создаёт кнопку "Сообщить об ошибке".
    """
    inline_keyboard = InlineKeyboardMarkup(row_width=1)
    report_button = InlineKeyboardButton(text=f'{'\U000026A0'}Сообщить об ошибке.', callback_data='report')
    inline_keyboard.add(report_button)
    return inline_keyboard
