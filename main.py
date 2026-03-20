# pip install psycopg2-binary
# pip install sqlalchemyq
from datetime import datetime, date

from sqlalchemy.orm import sessionmaker
import json

from fixtures.file_data import write_file_data
from model.book import Book
from model.publisher import Publisher
from model.sale import Sale
from model.shop import Shop
from model.stock import Stock
# from model.course import Course
# from model.homwork import Homework
from repository.repository import Repository


def main():
    write_file_data()

    repository = Repository()
    engine = repository.get_engine()
    repository.create_tables(engine)
    # сессия
    Session = sessionmaker(bind=engine)  # создали класс, который может создавать сессии
    session = Session()  # создаём сессию

    with open('fixtures/data.json', encoding='utf-8') as fr:
        data = json.load(fr)
    for record in data:
        model = {
            'publisher': Publisher,
            'shop': Shop,
            'book': Book,
            'stock': Stock,
            'sale': Sale
        }[record.get('model')]
        session.add(model(id=record.get('pk'), **record.get('fields')))
    session.commit()

    publisher_ = input("Введите имя автора: ")
    # publisher_ = 'Пушкин'

    subq = session.query(Publisher).filter(Publisher.name == publisher_).subquery()
    s = (session.query(Book.title.label("название книги"),  # Название книги
                       Shop.name.label("название магазина"),  # Название магазина
                       (Sale.price * Sale.count).label("стоимость покупки"),  # Общая стоимость
                       Sale.date_sale.label("дата покупки"))  # Дата продажи
         .join(Publisher, Book.id_publisher == Publisher.id)
         .join(Stock, Stock.id_book == Book.id)
         .join(Sale, Sale.id_stock == Stock.id)
         .join(Shop, Shop.id == Stock.id_shop)
         .filter(Book.id_publisher == subq.c.id).all())

    if s:
        # Вывод названий столбцов и значений
        # column_names = list(s[0]._mapping.keys())
        heads = ' | '.join(f'{row:<30}' for row in s[0]._mapping.keys())
        print(heads)
        print('-' * len(heads))
        for v in s:
            print(' | '.join(
                f'{str(value.strftime("%d-%m-%Y")):<30}' if isinstance(value, date) else f'{str(value):<30}' for value
                in v))
    else:
        print(f'Для автора "{publisher_}" не найдено продаж')

    # publ = Publisher(name="tyuir")
    # book = Book(title="qwewr", publisher=publ)
    # session.add_all([publ, book])
    # session.commit()

    # создание объектов
    # js = Course(name="JavaScript")
    # print(js.id)
    # print("***********************************")
    # hw1 = Homework(number=1, description="первое задание", course=js)
    # hw2 = Homework(number=2, description="второе задание (сложное)", course=js)
    #
    # session.add(js) # добавляем в сессию объекты, которые хотим добавить в базу данных
    # print(js.id)
    # print("***********************************")
    # session.add_all([hw1, hw2])
    # session.commit()  # фиксируем изменения
    # print(js.id)
    # print("***********************************")

    # запросы
    # for c in session.query(Course).all():
    #     print(c)
    # print("***********************************")
    # for h in session.query(Homework).all():
    #     print(h)
    # print("***********************************")
    # for h in session.query(Homework).filter(Homework.number > 1).all():
    #     print(h)
    # print("***********************************")
    # for h in session.query(Homework).filter(Homework.description.like('%слож%')).all():
    #     print(h)
    # print("***********************************")
    #
    # q1 = session.query(Course).join(Homework.course).all()
    # q = session.query(Course).join(Homework.course).filter(Homework.number == 1)
    # print(q)
    # print("***********************************")
    # for s in q.all():
    #     print(s.id, s.name)
    #     for hw in s.homework:
    #         print("\t", hw.id, hw.number, hw.description)
    # print("***********************************")

    # вложенный запрос
    # c2 = Course(name='Java')
    # session.add(c2)
    # session.commit()
    #
    # subq = session.query(Homework).filter(Homework.description.like("%сложн%")).subquery("simple_hw") # подзапрос
    # q = session.query(Course).join(subq, Course.id == subq.c.course_id) # результаты подзапроса subq хранятся в поле c
    # print(q)
    # for s in q.all():
    #     print(s.id, s.name)
    #     for hw in s.homework:
    #         print("\t", hw.id, hw.number, hw.description)

    # обновление объектов
    # s = session.query(Course).filter(Course.name == "JavaScript").update({"name": "NEW JavaScript"})
    # print(s)
    # session.commit()  # фиксируем изменения

    # удаление объектов
    # session.query(Course).filter(Course.name == 'Java').delete()
    # session.query(Homework).filter(Homework.number > 1).delete()
    # session.commit()  # фиксируем изменения
    session.close()


if __name__ == '__main__':
    main()
