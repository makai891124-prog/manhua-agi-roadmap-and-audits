import unittest
from pkg.calendar_age import full_years_between


class TestCalendarAgePublic(unittest.TestCase):
    def test_birthday_boundary_and_leap_years(self):
        self.assertEqual(full_years_between("2000-06-15", "2024-06-14"), 23)
        self.assertEqual(full_years_between("2000-06-15", "2024-06-15"), 24)
        self.assertEqual(full_years_between("1980-01-01", "2020-12-31"), 40)

    def test_reject_invalid_order_or_format(self):
        with self.assertRaises(ValueError):
            full_years_between("2025-05-01", "2025-04-30")
        with self.assertRaises(ValueError):
            full_years_between("2025-01-01T00:00:00", "2026-01-01")
