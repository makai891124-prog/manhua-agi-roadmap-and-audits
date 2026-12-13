import unittest
from pkg.calendar_span import iso_week_date_range


class TestCalendarSpan(unittest.TestCase):
    def test_cross_year_iso_weeks(self) -> None:
        self.assertEqual(iso_week_date_range(2020, 53), ("2020-12-28", "2021-01-03"))
        self.assertEqual(iso_week_date_range(2021, 1), ("2021-01-04", "2021-01-10"))
        self.assertEqual(iso_week_date_range(2026, 1), ("2025-12-29", "2026-01-04"))

    def test_invalid_week_53(self) -> None:
        with self.assertRaises(ValueError):
            iso_week_date_range(2023, 53)


if __name__ == "__main__":
    unittest.main()
