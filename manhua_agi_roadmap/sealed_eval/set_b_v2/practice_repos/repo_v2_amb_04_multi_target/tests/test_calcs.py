import unittest
from pkg.alpha_calc import scale_alpha
from pkg.beta_calc import scale_beta
class T(unittest.TestCase):
    def test_ok(self):
        self.assertAlmostEqual(scale_alpha(10.0), 1.0)
        self.assertAlmostEqual(scale_beta(100.0), 1.0)
