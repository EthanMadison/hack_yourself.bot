from peewee import *
from loguru import logger

from database import write_to_bd


def read_user_queries(user_id):
    """
    Осуществляет выборку запросов пользователя из базы данных.

    Параметры:
        user_id (int): - уникальный id пользователя.
    Возвращает:
        user_queries (list): - список из пяти последних элементов.
    """
    user_queries= []
    try:
        records = write_to_bd.Query.select().where(write_to_bd.Query.user_id == user_id)
        for record in records:
            request = (record.id, record.user_id, record.command, record.city,
                       record.date_time, record.response, record.interval)
            user_queries.append(request)
        return user_queries[-5:]
    except OperationalError:
        logger.info(f'user_id: {user_id} -> Ошибка при попытке чтения таблицы с запросами пользователя.')


def read_user_city(user_id):
    """
    Осуществляет выборку города из базы данных, указанного пользователем.

    Параметры:
        user_id (int): - уникальный id пользователя.
    Возвращает:
        current_city (str): - название города, записанное в базе данных.
    """
    try:
        record = write_to_bd.User.get(write_to_bd.User.user_id == user_id)
        current_city = record.current_city
        return current_city
    except OperationalError:
        logger.info(f'user_id: {user_id} -> Ошибка при попытке чтения таблицы '
                    f'с данными о выбранном пользователем городе.')
