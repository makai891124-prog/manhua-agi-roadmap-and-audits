import unittest
from decimal import Decimal
from pkg.ratio_calc import safe_ratio


class TestRatioCalcPublic(unittest.TestCase):
    def test_nonzero_ratio(self):
        self.assertEqual(safe_ratio(Decimal("6"), Decimal("3")), Decimal("2"))
