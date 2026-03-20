import os

import sqlalchemy
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Repository:
    def __init__(self):
        self.__driver = os.getenv('DB_DRIVER', 'postgresql')
        self.__host = os.getenv('DB_HOST', 'localhost:5432')  # localhost будет использоваться по умолчанию
        self.__user = os.getenv('DB_USER', 'postgres')  # postgres будет использоваться по умолчанию
        self.__password = os.getenv('DB_PASSWORD', 'postgres')  # postgres по умолчанию
        self.__db_name = os.getenv('DB_NAME', 'client_db')  # client_db будет использоваться по умолчанию

    def get_engine(self):
        dsn = self.__get_dsn()
        return sqlalchemy.create_engine(dsn)  # абстракция для подключения к базе данных

    def __get_dsn(self) -> str:
        dsn = f'{self.__driver}://{self.__user}:{self.__password}@{self.__host}/{self.__db_name}'
        return dsn
        # return "postgresql://postgres:postgres@localhost:5432/client_db" # data source name - "driver://login:password@server:port/nameDB"

    @staticmethod
    def create_tables(engine):
        Base.metadata.drop_all(engine)
        Base.metadata.create_all(engine)
