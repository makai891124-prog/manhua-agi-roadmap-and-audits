import unittest
from pkg.fee_domestic import calc_domestic_fee
from pkg.fee_overseas import calc_overseas_fee


class TestFeesPublic(unittest.TestCase):
    def test_fees(self):
        self.assertEqual(calc_domestic_fee(2.0), 10.0)
        self.assertEqual(calc_overseas_fee(2.0), 36.0)
