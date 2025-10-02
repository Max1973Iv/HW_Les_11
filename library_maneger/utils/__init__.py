''' - В подпакете `utils`:
     - Импортируйте функции, необходимые для использования в других модулях.
'''
print("инициализация подпакета utils")
from .data_validathion import validate_book_data
from .formatting import format_book_data
__all__ = ['validate_book_data', 'format_book_data']