import unittest
from pkg.range_expand import expand_int_ranges


class TestRangeExpandPublic(unittest.TestCase):
    def test_inclusive_sorted_unique(self):
        self.assertEqual(expand_int_ranges("5, 1-3, 2-4"), [1, 2, 3, 4, 5])
        self.assertEqual(expand_int_ranges("0-0"), [0])

    def test_invalid_specs(self):
        for bad in ("", "5-3", "1,,2"):
            with self.assertRaises(ValueError):
                expand_int_ranges(bad)
