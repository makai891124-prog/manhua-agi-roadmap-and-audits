import unittest
from pkg.range_expand import expand_int_ranges


class TestRangeExpandHidden(unittest.TestCase):
    def test_hidden_ranges_and_errors(self):
        self.assertEqual(expand_int_ranges("10-12, 1-2, 11"), [1, 2, 10, 11, 12])
        self.assertEqual(expand_int_ranges("  42 "), [42])
        for bad in ("   ", "1-2-3", "abc", "1-", "-2", "1,"):
            with self.assertRaises(ValueError):
                expand_int_ranges(bad)
