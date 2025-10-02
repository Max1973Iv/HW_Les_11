'''**Модуль `formatting.py`**
     - Функция `format_book_data(data: dict) -> str`: Форматирует данные
     книги для вывода в отчет. Пример формата: `Title: {title},
     Author: {author}, Genre: {genre}`.'''
def format_book_data(data: dict) -> str:
    return f'Автор: {data["author"]},Название: {data["title"]},Жанр: {data["genre"]}'