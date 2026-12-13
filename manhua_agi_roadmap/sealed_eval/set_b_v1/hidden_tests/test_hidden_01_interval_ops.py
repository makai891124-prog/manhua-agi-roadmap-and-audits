import unittest
from pkg.interval_ops import merge_intervals


class TestIntervalOpsHidden(unittest.TestCase):
    def test_hidden_negatives_contained_and_points(self):
        src = [(1, 10), (-5, -2), (-2, 0), (2, 5), (10, 10)]
        self.assertEqual(merge_intervals(src), [(-5, 0), (1, 10)])
        self.assertEqual(src, [(1, 10), (-5, -2), (-2, 0), (2, 5), (10, 10)])
        self.assertEqual(merge_intervals([(3, 3), (3, 4)]), [(3, 4)])
        with self.assertRaises(ValueError):
            merge_intervals([(1, 3), (0, -1)])
