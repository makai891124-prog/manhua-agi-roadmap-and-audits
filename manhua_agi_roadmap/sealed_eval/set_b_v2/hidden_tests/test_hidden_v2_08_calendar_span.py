import unittest
from pkg.calendar_span import iso_week_date_range


class TestCalendarSpanHidden(unittest.TestCase):
    def test_additional_years_and_53_week_years(self) -> None:
        self.assertEqual(iso_week_date_range(2015, 53), ("2015-12-28", "2016-01-03"))
        self.assertEqual(iso_week_date_range(2026, 53), ("2026-12-28", "2027-01-03"))
        self.assertEqual(iso_week_date_range(2024, 52), ("2024-12-23", "2024-12-29"))

    def test_reject_bool_zero_and_oob(self) -> None:
        for y, w in [(2024, 0), (2024, 53), (2024, -1), (0, 1), (10000, 1), (True, 1), (2024, True), ("2024", 1)]:
            with self.assertRaises(ValueError):
                iso_week_date_range(y, w)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
