import unittest
from decimal import Decimal
from pkg.moving_stats import rolling_median


class TestMovingStatsHidden(unittest.TestCase):
    def test_hidden_precision_and_errors(self):
        self.assertEqual(rolling_median(["0.1", "0.2"], 2), [Decimal("0.15")])
        self.assertEqual(rolling_median([-5, -1, -3, -2], 4), [Decimal("-2.5")])
        self.assertEqual(rolling_median([7, 8], 1), [Decimal("7"), Decimal("8")])
        with self.assertRaises(ValueError):
            rolling_median([], 1)
        with self.assertRaises(ValueError):
            rolling_median([True, 1], 2)
        with self.assertRaises(ValueError):
            rolling_median(["NaN", "1"], 2)
