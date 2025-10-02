'''*Модуль `report.py`**
     - Функция `generate_report(library: Library)`: Генерирует отчет
     о всех книгах в библиотеке в формате строки.'''
#условный импорт только для статической типизации: импортируется константа TYPE_CHECKING из модуля typing, а сам импорт класса Library из .catalog выполняется только если TYPE_CHECKING равен True (что происходит у проверяющих типов и некоторых IDE), но не выполняется во время выполнения программы. Это позволяет давать подсказки типов без реального импорта модуля в рантайме.
from typing import TYPE_CHECKING
if TYPE_CHECKING: from library_maneger.utils.formatting import format_book_data
def generate_report(library):
    from . import utils
    books = library.view_all_books()
    if not books:
        return "В библиотеке нет книг."
    report_lines = ["Отчет по книгам в библиотеке:"]
    for book in books:
        line = utils.format_book_data(book)
#        line = f'Название: "{book["title"]}", Автор: {book["author"]}, Жанр: {book["genre"]}'
        report_lines.append(line)
    return "\n".join(report_lines)
#        from library_maneger.utils.formatting import format_book_data
        # line = format_book_data(book)
        # report_lines.append(line)