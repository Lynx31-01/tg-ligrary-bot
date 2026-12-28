import unittest

from books import BOOKS, format_book, random_book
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


if __name__ == "__main__":
    unittest.main()
