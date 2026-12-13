import pytest

from main import BooksCollector
from data import ls_dicts_books


@pytest.fixture
def books_collector():
    return BooksCollector()


@pytest.fixture
def filled_collector():
    filled_collector = BooksCollector()
    for book in ls_dicts_books:
        book_name = book.get('name')
        book_genre = book.get('genre')
        filled_collector.add_new_book(book_name)
        filled_collector.set_book_genre(book_name, book_genre)
    return filled_collector
