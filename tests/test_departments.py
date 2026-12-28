import unittest
from datetime import datetime

from library import DEPARTMENTS, LIBRARY_TZ, department_hours_text, is_open_now, is_sanitary_day


class DepartmentScheduleTests(unittest.TestCase):
    def dt(self, year, month, day, hour=12, minute=0):
        return datetime(year, month, day, hour, minute, tzinfo=LIBRARY_TZ)

    def test_main_reader_services_closed_friday(self):
        self.assertFalse(is_open_now(self.dt(2026, 12, 25), "main"))

    def test_art_department_open_friday(self):
        self.assertTrue(is_open_now(self.dt(2026, 12, 25), "art"))

    def test_admin_lunch_break(self):
        self.assertFalse(is_open_now(self.dt(2026, 12, 28, 13, 15), "admin"))
        self.assertTrue(is_open_now(self.dt(2026, 12, 28, 14, 0), "admin"))

    def test_second_monday_is_sanitary_for_main(self):
        # December 14, 2026 is the second Monday.
        self.assertTrue(is_sanitary_day("main", self.dt(2026, 12, 14)))
        self.assertFalse(is_open_now(self.dt(2026, 12, 14, 12), "main"))

    def test_first_tuesday_is_sanitary_for_art(self):
        # December 1, 2026 is the first Tuesday.
        self.assertTrue(is_sanitary_day("art", self.dt(2026, 12, 1)))
        self.assertFalse(is_open_now(self.dt(2026, 12, 1, 12), "art"))

    def test_each_department_has_address_and_days(self):
        for key, spec in DEPARTMENTS.items():
            self.assertTrue(spec["address"])
            self.assertTrue(spec["days"])

    def test_hours_are_available_in_all_languages(self):
        for lang in ("be", "ru", "en", "uk", "pl"):
            self.assertIn("10:00", department_hours_text(lang, "main"))


if __name__ == "__main__":
    unittest.main()
