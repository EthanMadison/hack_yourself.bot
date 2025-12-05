from loguru import logger
from loader import bot
import handlers
from telebot.custom_filters import StateFilter
from utils.set_bot_commands import set_default_commands
from database import write_to_bd

if __name__ == "__main__":
    logger.add("log_file.log", rotation="10 MB", format="{time:DD-MM-YYYY at HH:mm:ss} | {level} | {message}")
    write_to_bd.create_db()
    bot.add_custom_filter(StateFilter(bot))
    set_default_commands(bot)
    bot.infinity_polling(none_stop=True)
