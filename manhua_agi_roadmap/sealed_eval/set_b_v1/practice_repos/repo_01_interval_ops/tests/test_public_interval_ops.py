import unittest
from pkg.interval_ops import merge_intervals


class TestIntervalOpsPublic(unittest.TestCase):
    def test_unsorted_overlapping_and_touching(self):
        data = [(5, 7), (1, 3), (3, 5), (10, 12)]
        self.assertEqual(merge_intervals(data), [(1, 7), (10, 12)])
        self.assertEqual(data, [(5, 7), (1, 3), (3, 5), (10, 12)])

    def test_empty_and_invalid(self):
        self.assertEqual(merge_intervals([]), [])
        with self.assertRaises(ValueError):
            merge_intervals([(4, 2)])
