#'''**Модуль `catalog.py`**
class Library:
  '''Класс `Library` для управления книгами. Класс включает методы для:
       - Добавления книги (с атрибутами: название, автор, жанр).
       - Удаления книги по названию.
       - Поиска книги по названию, автору и жанру.
       - Просмотра всех книг в библиотеке.'''
  def __init__(self):
    self.books = []
#
  def add_book(self, title:str, author:str, genre:str):
    from . import utils
    book = {'title': title, 'author': author, 'genre': genre}
    if not utils.validate_book_data(book):
        print(f'Некорректные данные книги: {book}')
        return
    self.books.append(book)
    print(f'Книга "{title}" добавлена в библиотеку.')
#
  def remove_book(self, title):
    for book in self.books:
        if book['title'] == title:
            self.books.remove(book)
            print(f'Книга "{title}" удалена из библиотеки.')
            return
#
  def search_by_title(self, title):
    results = [book for book in self.books if book['title'] == title]
    return results
#
  def search_by_author(self, author):
    results = [book for book in self.books if book['author'] == author]
    return results
#
  def search_by_genre(self, genre):
    results = [book for book in self.books if book['genre'] == genre]
    return results
#
  def view_all_books(self):
    return self.books