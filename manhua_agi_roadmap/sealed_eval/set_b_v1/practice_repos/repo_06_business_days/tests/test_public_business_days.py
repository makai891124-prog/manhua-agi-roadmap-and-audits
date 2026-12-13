import unittest
from pkg.business_days import add_business_days


class TestBusinessDaysPublic(unittest.TestCase):
    def test_weekend_and_holiday_skip(self):
        # 2026-12-11 is Friday
        self.assertEqual(add_business_days("2026-12-11", 1), "2026-12-14")
        self.assertEqual(add_business_days("2026-12-11", 1, holidays=["2026-12-14"]), "2026-12-15")
        self.assertEqual(add_business_days("2026-12-14", -2), "2026-12-10")
        self.assertEqual(add_business_days("2026-12-11", 0), "2026-12-11")

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            add_business_days("2026-13-40", 1)
