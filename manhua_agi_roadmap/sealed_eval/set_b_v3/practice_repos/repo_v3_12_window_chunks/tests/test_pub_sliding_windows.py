import unittest
from pkg.sliding_windows import sliding_chunks


class TestSlidingWindowsPublic(unittest.TestCase):
    def test_step_and_full_windows_only(self):
        self.assertEqual(sliding_chunks([1, 2, 3, 4, 5], 3, step=1), [[1, 2, 3], [2, 3, 4], [3, 4, 5]])
        self.assertEqual(sliding_chunks([1, 2, 3, 4, 5], 3, step=2), [[1, 2, 3], [3, 4, 5]])
        self.assertEqual(sliding_chunks([1, 2, 3, 4], 3, step=2), [[1, 2, 3]])

    def test_invalid_args(self):
        with self.assertRaises(ValueError):
            sliding_chunks([1, 2], 0, step=1)
        with self.assertRaises(ValueError):
            sliding_chunks([1, 2], 2, step=0)
