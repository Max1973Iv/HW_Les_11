'''**Модуль `data_validation.py`**
     - Функция `validate_book_data(data: dict) -> bool`: Проверяет
     корректность данных книги. Например, проверяет, что все обязательные
     поля присутствуют и корректны.'''
def validate_book_data(data: dict) -> bool:
    required_fields = {'title', 'author', 'genre'}
    if not all(field in data for field in required_fields):
        return False
    if not all(isinstance(data[field], str) and data[field].strip() for field in required_fields):
        return False
    return True