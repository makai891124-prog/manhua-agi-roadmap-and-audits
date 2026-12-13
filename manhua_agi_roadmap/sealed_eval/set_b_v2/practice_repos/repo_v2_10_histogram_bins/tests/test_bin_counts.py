import unittest
from pkg.bin_counts import count_into_bins


class TestBinCounts(unittest.TestCase):
    def test_boundaries_and_out_of_range(self) -> None:
        self.assertEqual(
            count_into_bins([-5.0, 0.0, 4.9, 5.0, 10.0, 12.0], [0.0, 5.0, 10.0]),
            [2, 2],
        )

    def test_invalid_edges_and_nan(self) -> None:
        with self.assertRaises(ValueError):
            count_into_bins([1.0], [0.0, 5.0, 5.0])
        with self.assertRaises(ValueError):
            count_into_bins([float("nan")], [0.0, 1.0])


if __name__ == "__main__":
    unittest.main()
