#
import sys
try:
   sys.stdout.reconfigure(encoding='utf-8')  # Python 3.7+
except Exception:
   pass
#
import library_maneger
# проверим, что пакет импортирован корректно
print(library_maneger.__name__)
#
# добавим книгу
lib=library_maneger.Library()
#lib=catalog.Library()
lib.add_book("The Great Gatsby", "F. Scott Fitzgerald", "Fiction")
#
# добавим еще одну книгу
lib.add_book("To Kill a Mockingbird", "Harper Lee", "Fiction")
# # добавим третью книгу (некорректные данные)
lib.add_book("", "George Orwell", "Dystopian")
# # добавим четвертую книгу (корректные данные)
lib.add_book("1984", "George Orwell", "Dystopian")
# просмотр всех книг
print(lib.view_all_books())
# удаление книги
lib.remove_book("1984")
# поиск по названию
print(lib.search_by_title("The Great Gatsby"))
# поиск по автору
print(lib.search_by_author("Harper Lee"))
# поиск по жанру
print(lib.search_by_genre("Fiction"))
# # генерация отчета
report = library_maneger.generate_report(lib)
print(report)