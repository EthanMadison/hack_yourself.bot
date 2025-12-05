from peewee import *
from loguru import logger

db = SqliteDatabase('database/database.db')


class BaseModel(Model):
    class Meta:
        database = db # эта модель использует базу данных "database.db".


class User(BaseModel):
    user_id = IntegerField(unique=True) # user_id пользователя.
    username = CharField() # публичное имя пользователя.
    full_name = CharField() # полное имя пользователя.
    current_city = CharField(null=True) # выбранный пользователем город.


class Query(BaseModel):
    user_id = IntegerField() # user_id пользователя.
    command = CharField() # команда, выбранная пользователем.
    city = CharField() # название города, выбранного пользователем.
    date_time = CharField() # дата и время вызова команды пользователем.
    response = CharField() # ответ, полученный на запрос от пользователя.
    interval = IntegerField(null=True) # количество дней, выбранных пользователем.


class Report(BaseModel):
    user_id = IntegerField() # user_id пользователя.
    date_time = CharField() # дата и время вызова команды пользователем.
    report_text = CharField() # текстовое сообщение, отправленное пользователем.


def create_db():
    """
    Создаёт базу данных с таблицами "Пользователь", "Запрос", "Репорт".
    """
    try:
        db.connect()
        db.create_tables([User, Query, Report])
        logger.info(f'База данных успешно создана "{db}".')
    except OperationalError:
        logger.info(f'Ошибка при создании базы данных. "{db}".')


def add_user(user_id, username, full_name):
    """
    Добавляет данные о пользователе в базу данных.

    Параметры:
        user_id (int): - уникальный id пользователя;
        username (str): - имя пользователя;
        full_name (set): - полное имя и фамилия пользователя.
    Возвращает:
        True (bool): - в случае, если пользователь отсутствует в базе данных;
        False (bool): - в случае, если пользователь существует в базе данных.
    """
    try:
        with db:
            User.create(user_id=user_id,
                        username=username,
                        full_name=full_name)
            logger.info(f'user_id: {user_id} -> В базу данных внесён новый пользователь.')
            return True
    except IntegrityError:
        logger.info(f'user_id: {user_id} -> Данный пользователь уже существует в базе данных.')
        return False


def add_city(user_id, new_city):
    """
    Добавляет в базу данных название города, выбранного пользователем.

    Параметры:
        user_id (int): - уникальный id пользователя;
        new_city (str): - название города, выбранного пользователем.
    """
    city = User.get(User.user_id == user_id)
    city.current_city = new_city
    city.save()
    logger.info(f'user_id: {user_id} -> Пользователь выбрал город "{new_city}".')


def add_query(data):
    """
    Добавляет в базу запрос, отправленный пользователем.

    Параметры:
        data (dict): - содержит информацию о запросе пользователя, а именно: id пользователя, выбранная команда,
        текущий город, дата и время, выбранное количество дней и ответ, полученный на запрос.
    """
    try:
        with db:
            Query.create(user_id=data['user_id'],
                         command=data['command'],
                         city=data['city'],
                         date_time=data['date_time'],
                         interval=data['interval'],
                         response=data['response'],
                         )
            logger.info(f'user_id: {data['user_id']} -> В базу данных добавлен новый запрос.')
    except OperationalError:
        logger.info(f'user_id: {data['user_id']} -> Ошибка при попытке добавить запрос в базу данных "{db}".')


def add_report(user_id, date_time, text):
    """
    Добавляет в базу сообщение от пользователя, отправленное через кнопку "Сообщить об ошибке."

    Параметры:
        user_id (int): - уникальный id пользователя;
        date_time (str): - дата и время отправки сообщения;
        report_text (str): - текстовая информация, отправленная пользователем.
    """
    try:
        with db:
            Report.create(user_id=user_id,
                          date_time=date_time,
                          report_text=text
                          )
            logger.info(f'user_id: {user_id} -> В базу данных добавлено новое сообщение об ошибке.')
    except OperationalError:
        logger.info(f'user_id: {user_id} -> Ошибка при попытке добавить сообщение об ошибке в базу данных "{db}".')
