import unittest
from decimal import Decimal
from pkg.quantile_util import linear_percentile


class TestQuantileUtilHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(linear_percentile([7.5], 50), Decimal("7.5"))
        self.assertEqual(linear_percentile((-10, 0, 10), 0), Decimal("-10"))
        self.assertEqual(linear_percentile((-10, 0, 10), 100), Decimal("10"))
        self.assertEqual(linear_percentile(["1.5", "3.5", "2.5"], 75), Decimal("3.0"))
        for bad_vals, bad_pct in (
            ([], 0),
            ([1, True], 50),
            ([1, float("nan")], 50),
            ([1, float("inf")], 50),
            ([1, None], 50),
            ([1, "abc"], 50),
            ([1, 2], -0.1),
            ([1, 2], 100.1),
            ([1, 2], True),
            ([1, 2], float("nan")),
            ("123", 50),
        ):
            with self.assertRaises(ValueError):
                linear_percentile(bad_vals, bad_pct)
