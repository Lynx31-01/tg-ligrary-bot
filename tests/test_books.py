import unittest

from books import BOOKS, GENRES, books_by_genre, format_book, random_book
from texts import TEXTS


class BooksTest(unittest.TestCase):
    def test_catalog_has_required_fields(self):
        self.assertGreaterEqual(len(BOOKS), 1)
        for book in BOOKS:
            self.assertTrue(book["title"].strip())
            self.assertTrue(book["author"].strip())
            for lang in TEXTS:
                self.assertTrue(book["description"][lang].strip())

    def test_format_book_for_all_languages(self):
        book = BOOKS[0]
        for lang in TEXTS:
            formatted = format_book(book, lang)
            self.assertIn(book["title"], formatted)
            self.assertIn(book["author"], formatted)
            self.assertIn(book["description"][lang], formatted)

    def test_random_book_returns_catalog_entry(self):
        self.assertIn(random_book(), BOOKS)

    def test_every_book_has_a_valid_genre(self):
        for book in BOOKS:
            self.assertIn(book.get("genre"), GENRES)

    def test_genre_filter_returns_only_matching_books(self):
        for genre in GENRES:
            selected = books_by_genre(genre)
            self.assertTrue(selected)
            self.assertTrue(all(book["genre"] == genre for book in selected))

    def test_favourite_books_are_in_catalogue(self):
        titles = {book["title"] for book in BOOKS}
        self.assertIn("Фауст", titles)
        self.assertIn("Пикник на обочине", titles)


if __name__ == "__main__":
    unittest.main()
