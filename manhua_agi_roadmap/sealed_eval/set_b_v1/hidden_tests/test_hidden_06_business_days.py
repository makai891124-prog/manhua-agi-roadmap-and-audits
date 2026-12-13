import unittest
from pkg.business_days import add_business_days


class TestBusinessDaysHidden(unittest.TestCase):
    def test_hidden_leap_year_boundary_and_weekend_start(self):
        self.assertEqual(add_business_days("2024-02-28", 2), "2024-03-01")
        self.assertEqual(add_business_days("2026-12-31", 2, holidays=["2027-01-01"]), "2027-01-05")
        # 2026-12-12 is Saturday, 2026-12-13 is Sunday
        self.assertEqual(add_business_days("2026-12-12", 1), "2026-12-14")
        self.assertEqual(add_business_days("2026-12-13", -1), "2026-12-11")
        with self.assertRaises(ValueError):
            add_business_days("2026-12-11", 1, holidays=["bad-date"])
