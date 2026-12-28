import unittest
from datetime import datetime

from library import hours_text, is_open_now
from quotes import QUOTES


def at(day: int, hour: int, minute: int = 0) -> datetime:
    from library import LIBRARY_TZ

    return datetime(2025, 1, day, hour, minute, tzinfo=LIBRARY_TZ)


class IsOpenNowTest(unittest.TestCase):
    def test_monday_midday(self):
        self.assertTrue(is_open_now(at(6, 12)))

    def test_monday_before_opening(self):
        self.assertFalse(is_open_now(at(6, 9, 59)))

    def test_monday_at_opening(self):
        self.assertTrue(is_open_now(at(6, 10)))

    def test_monday_at_closing(self):
        self.assertFalse(is_open_now(at(6, 19)))

    def test_friday_closed(self):
        self.assertFalse(is_open_now(at(10, 12)))

    def test_saturday_before_closing(self):
        self.assertTrue(is_open_now(at(11, 17, 59)))

    def test_saturday_at_closing(self):
        self.assertFalse(is_open_now(at(11, 18)))

    def test_sunday_at_opening(self):
        self.assertTrue(is_open_now(at(12, 10)))

    def test_naive_datetime_uses_library_timezone(self):
        self.assertTrue(is_open_now(datetime(2025, 1, 6, 12, 0)))


class HoursTextTest(unittest.TestCase):
    def test_friday_closed_in_russian(self):
        self.assertIn("Пятница: закрыто", hours_text("ru"))

    def test_seven_lines(self):
        for lang in ("be", "ru", "en", "uk", "pl"):
            self.assertEqual(len(hours_text(lang).splitlines()), 7)


class QuotesTest(unittest.TestCase):
    def test_all_languages_have_quotes(self):
        for lang in ("be", "ru", "en", "uk", "pl"):
            self.assertGreaterEqual(len(QUOTES[lang]), 1)
            for quote in QUOTES[lang]:
                self.assertIsInstance(quote, str)
                self.assertTrue(quote.strip())


if __name__ == "__main__":
    unittest.main()
