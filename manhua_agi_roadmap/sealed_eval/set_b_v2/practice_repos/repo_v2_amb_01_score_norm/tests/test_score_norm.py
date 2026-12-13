import unittest
from pkg.score_norm import normalize_scores
class T(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(normalize_scores([2.0, 4.0, 6.0]), [0.0, 0.5, 1.0])
