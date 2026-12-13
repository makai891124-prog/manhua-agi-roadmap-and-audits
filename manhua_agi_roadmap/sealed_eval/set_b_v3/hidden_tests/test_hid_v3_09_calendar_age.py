import unittest
from pkg.calendar_age import full_years_between


class TestCalendarAgeHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(full_years_between("2000-02-29", "2025-02-28"), 24)
        self.assertEqual(full_years_between("2000-02-29", "2025-03-01"), 25)
        self.assertEqual(full_years_between("2000-02-29", "2024-02-29"), 24)
        self.assertEqual(full_years_between("2026-07-04", "2026-07-04"), 0)
        for b, a in (
            ("2025-02-29", "2026-03-01"),
            ("2020-1-1", "2025-01-01"),
            ("2025-01-02", "2025-01-01"),
            (None, "2025-01-01"),
            ("2020-01-01", 20250101),
        ):
            with self.assertRaises(ValueError):
                full_years_between(b, a)
