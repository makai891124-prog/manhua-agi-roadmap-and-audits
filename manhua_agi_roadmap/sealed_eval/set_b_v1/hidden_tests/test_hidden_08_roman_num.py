import unittest
from pkg.roman_num import roman_to_int


class TestRomanNumHidden(unittest.TestCase):
    def test_hidden_bounds_and_malformed(self):
        self.assertEqual(roman_to_int("MMMCMXCIX"), 3999)
        self.assertEqual(roman_to_int("CDXLIV"), 444)
        self.assertEqual(roman_to_int("IX"), 9)
        self.assertEqual(roman_to_int("CM"), 900)
        for bad in ("IIV", "VX", "MMMM", "XM", "ABC", "   ", "IL"):
            with self.assertRaises(ValueError):
                roman_to_int(bad)
