import pytest

from data import ls_dicts_books, test_book


class TestBooksCollector:
    def test_add_new_book_without_genre(self, books_collector):
        books_collector.add_new_book(test_book)
        assert len(books_collector.get_books_genre()) == 1

    def test_add_duplicate_book_without_genre(self, books_collector):
        books_collector.add_new_book(test_book)
        books_collector.add_new_book(test_book)
        assert len(books_collector.get_books_genre()) == 1

    @pytest.mark.parametrize('book_name', ['', 'a' * 41])
    def test_add_new_book_invalid_length(self, books_collector, book_name):
        books_collector.add_new_book(book_name)
        assert len(books_collector.get_books_genre()) == 0

    @pytest.mark.parametrize(
        'book_name,book_genre',
        [
            ['Возвращение короля', 'Фантастика'],
            ['Трое в лодке, не считая собаки', 'Комедии']
        ]
    )
    def test_set_book_genre(self, books_collector, book_name, book_genre):
        books_collector.add_new_book(book_name)
        books_collector.set_book_genre(book_name, book_genre)
        assert books_collector.get_book_genre(book_name) == book_genre

    def test_set_book_genre_invalid_name(self, books_collector):
        book_name = '1984'
        book_genre = 'Антиутопия'
        invalid_book_name = '1983'
        books_collector.add_new_book(book_name)
        books_collector.set_book_genre(invalid_book_name, book_genre)
        assert books_collector.get_book_genre(invalid_book_name) is None

    @pytest.mark.parametrize(
        'book_name,book_genre',
        [
            ['Возвращение короля', 'Наука'],
            ['Трое в лодке, не считая собаки', 'Философия']
        ]
    )
    def test_set_book_genre_invalid_genre(self, books_collector, book_name, book_genre):
        books_collector.add_new_book(book_name)
        books_collector.set_book_genre(book_name, book_genre)
        assert books_collector.get_book_genre(book_name) == ''

    @pytest.mark.parametrize(
        'book_name,book_genre',
        [
            ['Возвращение короля', 'Фантастика'],
            ['Трое в лодке, не считая собаки', 'Комедии']
        ]
    )
    def test_get_book_genre(self, filled_collector, book_name, book_genre):
        assert filled_collector.get_book_genre(book_name) == book_genre

    def test_get_books_with_specific_genre(self, filled_collector):
        assert len(filled_collector.get_books_with_specific_genre('Комедии')) == 2

    def test_get_books_genre(self, filled_collector):
        assert len(filled_collector.get_books_genre()) == len(ls_dicts_books)

    @pytest.mark.parametrize(
        'book_name,child_book',
        [
            ['Возвращение короля', True],
            ['Трое в лодке, не считая собаки', True],
            ['Призрак дома на холме', False],
            ['Лунный камень', False]
        ]
    )
    def test_get_books_for_children(self, filled_collector, book_name, child_book):
        ls_child_books = filled_collector.get_books_for_children()
        assert (book_name in ls_child_books) == child_book

    def test_add_book_in_favorites(self, filled_collector):
        filled_collector.add_book_in_favorites(test_book)
        ls_favorite_books = filled_collector.get_list_of_favorites_books()
        assert (test_book in ls_favorite_books)

    def test_add_book_in_favorites_duplicate(self, filled_collector):
        filled_collector.add_book_in_favorites(test_book)
        filled_collector.add_book_in_favorites(test_book)
        ls_favorite_books = filled_collector.get_list_of_favorites_books()
        assert (len(ls_favorite_books) == 1)

    def test_delete_book_from_favorites(self, filled_collector):
        filled_collector.add_book_in_favorites(test_book)
        filled_collector.delete_book_from_favorites(test_book)
        ls_favorite_books = filled_collector.get_list_of_favorites_books()
        assert test_book not in ls_favorite_books

    def test_get_list_of_favorites_books(self, filled_collector):
        filled_collector.add_book_in_favorites(test_book)
        ls_favorite_books = filled_collector.get_list_of_favorites_books()
        assert (len(ls_favorite_books) == 1 and test_book in ls_favorite_books)
