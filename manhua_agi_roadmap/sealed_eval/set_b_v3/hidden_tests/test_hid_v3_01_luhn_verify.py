import unittest
from pkg.luhn_verify import is_valid_luhn


class TestLuhnVerifyHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertTrue(is_valid_luhn("18"))
        self.assertTrue(is_valid_luhn("00"))
        self.assertFalse(is_valid_luhn("19"))
        self.assertTrue(is_valid_luhn("  0000 - 0000  "))
        for bad in ("", "   ", "---", "0", "12.34", "12_34", "١٨", 12345, None):
            with self.assertRaises(ValueError, msg=f"Should reject {bad!r}"):
                is_valid_luhn(bad)
