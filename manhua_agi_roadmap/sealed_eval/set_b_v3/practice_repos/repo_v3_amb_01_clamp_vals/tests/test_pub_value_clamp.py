import unittest
from pkg.value_clamp import clamp_series


class TestValueClampPublic(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(clamp_series([-5.0, 2.0, 15.0], 0.0, 10.0), [0.0, 2.0, 10.0])
