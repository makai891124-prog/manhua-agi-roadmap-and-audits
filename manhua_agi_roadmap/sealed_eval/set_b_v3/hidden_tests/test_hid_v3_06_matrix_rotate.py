import unittest
from pkg.matrix_rotate import rotate_matrix_cw


class TestMatrixRotateHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(rotate_matrix_cw([[42]]), [[42]])
        self.assertEqual(rotate_matrix_cw([[1, 2, 3, 4]]), [[1], [2], [3], [4]])
        self.assertEqual(rotate_matrix_cw([[1], [2], [3]]), [[3, 2, 1]])
        orig = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        cur = orig
        for _ in range(4):
            cur = rotate_matrix_cw(cur)
        self.assertEqual(cur, orig)
        for bad in ([], [[]], [[], []], [[1, 2], [3, 4, 5]], "abc", [1, 2], None):
            with self.assertRaises(ValueError):
                rotate_matrix_cw(bad)
