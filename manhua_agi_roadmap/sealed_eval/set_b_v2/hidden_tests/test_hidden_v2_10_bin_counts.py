import unittest
from pkg.bin_counts import count_into_bins


class TestBinCountsHidden(unittest.TestCase):
    def test_empty_single_bin_and_negatives(self) -> None:
        self.assertEqual(count_into_bins([], [-10, 0, 10]), [0, 0])
        self.assertEqual(count_into_bins([-2.5, -1.0, 0.0], [-2.5, 0.0]), [3])
        self.assertEqual(count_into_bins([-2.6, 0.1], [-2.5, 0.0]), [0])

    def test_reject_bool_inf_and_short_edges(self) -> None:
        with self.assertRaises(ValueError):
            count_into_bins([1.0], [0.0])
        with self.assertRaises(ValueError):
            count_into_bins([1.0], [5.0, 2.0])
        with self.assertRaises(ValueError):
            count_into_bins([True], [0.0, 2.0])
        with self.assertRaises(ValueError):
            count_into_bins([1.0], [0.0, float("inf")])
        with self.assertRaises(ValueError):
            count_into_bins([float("-inf")], [0.0, 2.0])


if __name__ == "__main__":
    unittest.main()
