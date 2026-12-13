import unittest
from pkg.luhn_verify import is_valid_luhn


class TestLuhnVerifyPublic(unittest.TestCase):
    def test_valid_and_invalid_with_separators(self):
        self.assertTrue(is_valid_luhn("79927398713"))
        self.assertTrue(is_valid_luhn("4532-0151-1283-0366"))
        self.assertTrue(is_valid_luhn("4532 0151 1283 0366"))
        self.assertFalse(is_valid_luhn("79927398714"))

    def test_reject_invalid_inputs(self):
        with self.assertRaises(ValueError):
            is_valid_luhn("5")
        with self.assertRaises(ValueError):
            is_valid_luhn("1234A6")
