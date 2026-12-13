import unittest
from decimal import Decimal
from pkg.quantile_util import linear_percentile


class TestQuantileUtilPublic(unittest.TestCase):
    def test_percentiles(self):
        data = [40, 10, 30, 20]
        self.assertEqual(linear_percentile(data, 50), Decimal("25"))
        self.assertEqual(linear_percentile(data, 25), Decimal("17.5"))
        self.assertEqual(data, [40, 10, 30, 20])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            linear_percentile([], 50)
        with self.assertRaises(ValueError):
            linear_percentile([1, 2], 120)
