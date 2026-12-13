import unittest
from pkg.grid_walk import spiral_order


class TestGridWalkHidden(unittest.TestCase):
    def test_empty_and_thin_shapes(self) -> None:
        self.assertEqual(spiral_order([]), [])
        self.assertEqual(spiral_order([[]]), [])
        self.assertEqual(spiral_order([[], []]), [])
        self.assertEqual(spiral_order([[42]]), [42])
        self.assertEqual(spiral_order([[1, 2, 3]]), [1, 2, 3])
        self.assertEqual(spiral_order([[1], [2], [3], [4]]), [1, 2, 3, 4])
        self.assertEqual(spiral_order([[1, 2], [3, 4], [5, 6], [7, 8]]), [1, 2, 4, 6, 8, 7, 5, 3])

    def test_tuples_and_ragged(self) -> None:
        self.assertEqual(spiral_order(((1, 2), (3, 4))), [1, 2, 4, 3])
        with self.assertRaises(ValueError):
            spiral_order([[], [1]])


if __name__ == "__main__":
    unittest.main()
