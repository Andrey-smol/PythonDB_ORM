import json


def write_file_data():
    json_ = [
        {
            'model': 'publisher',
            'pk': 1,
            'fields': {
                'name': 'Пушкин'
            }
        },
        {
            'model': 'publisher',
            'pk': 2,
            'fields': {
                'name': 'Толстой'
            }
        },
        {
            'model': 'book',
            'pk': 1,
            'fields': {
                'title': 'Капитанская дочка',
                'id_publisher': 1
            }
        },
        {
            'model': 'book',
            'pk': 2,
            'fields': {
                'title': 'Руслан и Людмила',
                'id_publisher': 1
            }
        },
        {
            'model': 'book',
            'pk': 3,
            'fields': {
                'title': 'Евгений Онегин',
                'id_publisher': 1
            }
        },
        {
            'model': 'book',
            'pk': 4,
            'fields': {
                'title': 'Война и мир',
                'id_publisher': 2
            }
        },
        {
            'model': 'shop',
            'pk': 1,
            'fields': {
                'name': 'Буквоед',
            }
        },
        {
            'model': 'shop',
            'pk': 2,
            'fields': {
                'name': 'Лабиринт',
            }
        },
        {
            'model': 'shop',
            'pk': 3,
            'fields': {
                'name': 'Книжный дом',
            }
        },
        {
            'model': 'stock',
            'pk': 1,
            'fields': {
                'id_book': 1,
                'id_shop': 1,
                'count': 20
            }
        },
        {
            'model': 'stock',
            'pk': 2,
            'fields': {
                'id_book': 1,
                'id_shop': 2,
                'count': 30
            }
        },
        {
            'model': 'stock',
            'pk': 3,
            'fields': {
                'id_book': 1,
                'id_shop': 3,
                'count': 2
            }
        },
        {
            'model': 'stock',
            'pk': 4,
            'fields': {
                'id_book': 2,
                'id_shop': 1,
                'count': 200
            }
        },
        {
            'model': 'stock',
            'pk': 5,
            'fields': {
                'id_book': 2,
                'id_shop': 2,
                'count': 300
            }
        },
        {
            'model': 'stock',
            'pk': 6,
            'fields': {
                'id_book': 2,
                'id_shop': 3,
                'count': 20
            }
        },
        {
            'model': 'stock',
            'pk': 7,
            'fields': {
                'id_book': 3,
                'id_shop': 1,
                'count': 20
            }
        },
        {
            'model': 'stock',
            'pk': 8,
            'fields': {
                'id_book': 3,
                'id_shop': 2,
                'count': 30
            }
        },
        {
            'model': 'stock',
            'pk': 9,
            'fields': {
                'id_book': 3,
                'id_shop': 3,
                'count': 2
            }
        },
        {
            'model': 'stock',
            'pk': 10,
            'fields': {
                'id_book': 4,
                'id_shop': 1,
                'count': 20
            }
        },
        {
            'model': 'stock',
            'pk': 11,
            'fields': {
                'id_book': 4,
                'id_shop': 2,
                'count': 30
            }
        },
        {
            'model': 'sale',
            'pk': 1,
            'fields': {
                'price': 200,
                'date_sale': '09-11-2022',
                'id_stock': 1,
                'count': 2
            }
        },
        {
            'model': 'sale',
            'pk': 2,
            'fields': {
                'price': 300,
                'date_sale': '09-05-2022',
                'id_stock': 2,
                'count': 10
            }
        },

    ]

    with open('fixtures/data.json', 'w', encoding='utf-8') as fw:
        json.dump(json_, fw, indent=4, ensure_ascii=False)
