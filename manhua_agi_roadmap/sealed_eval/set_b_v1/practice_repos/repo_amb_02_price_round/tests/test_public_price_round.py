import unittest
from decimal import Decimal
from pkg.price_round import round_currency


class TestPriceRoundPublic(unittest.TestCase):
    def test_already_two_decimals(self):
        self.assertEqual(round_currency(Decimal("12.34")), Decimal("12.34"))
