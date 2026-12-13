import unittest
from pkg.matrix_rotate import rotate_matrix_cw


class TestMatrixRotatePublic(unittest.TestCase):
    def test_square_and_rect(self):
        m = [[1, 2], [3, 4], [5, 6]]
        self.assertEqual(rotate_matrix_cw(m), [[5, 3, 1], [6, 4, 2]])
        self.assertEqual(m, [[1, 2], [3, 4], [5, 6]])

    def test_reject_invalid(self):
        with self.assertRaises(ValueError):
            rotate_matrix_cw([])
        with self.assertRaises(ValueError):
            rotate_matrix_cw([[1, 2], [3]])
