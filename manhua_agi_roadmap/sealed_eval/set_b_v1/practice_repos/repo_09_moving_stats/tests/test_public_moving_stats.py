import unittest
from decimal import Decimal
from pkg.moving_stats import rolling_median


class TestMovingStatsPublic(unittest.TestCase):
    def test_odd_and_even_windows(self):
        self.assertEqual(rolling_median([3, 1, 4, 2, 5], 3), [Decimal("3"), Decimal("2"), Decimal("4")])
        self.assertEqual(rolling_median([1, 2, 3, 4], 2), [Decimal("1.5"), Decimal("2.5"), Decimal("3.5")])

    def test_invalid_window(self):
        with self.assertRaises(ValueError):
            rolling_median([1, 2], 0)
        with self.assertRaises(ValueError):
            rolling_median([1, 2], 3)
