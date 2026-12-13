import unittest
from pkg.sliding_windows import sliding_chunks


class TestSlidingWindowsHidden(unittest.TestCase):
    def test_hidden_edges(self):
        src = (10, 20, 30, 40, 50, 60)
        self.assertEqual(sliding_chunks(src, 2, step=3), [[10, 20], [40, 50]])
        self.assertEqual(sliding_chunks([1, 2, 3], 3, step=1), [[1, 2, 3]])
        self.assertEqual(sliding_chunks([1, 2], 3, step=1), [])
        self.assertEqual(sliding_chunks([], 2, step=1), [])
        for bad_items, bad_sz, bad_st in (
            ("abcd", 2, 1),
            (None, 2, 1),
            ([1, 2, 3], -1, 1),
            ([1, 2, 3], True, 1),
            ([1, 2, 3], 2, False),
            ([1, 2, 3], 2, -2),
        ):
            with self.assertRaises(ValueError):
                sliding_chunks(bad_items, bad_sz, step=bad_st)
