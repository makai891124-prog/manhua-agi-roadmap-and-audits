import unittest
from pkg.grid_walk import spiral_order


class TestGridWalk(unittest.TestCase):
    def test_rectangular_and_immutability(self) -> None:
        m = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        snap = [list(r) for r in m]
        self.assertEqual(spiral_order(m), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7])
        self.assertEqual(m, snap)

    def test_ragged_raises(self) -> None:
        with self.assertRaises(ValueError):
            spiral_order([[1, 2], [3]])


if __name__ == "__main__":
    unittest.main()
