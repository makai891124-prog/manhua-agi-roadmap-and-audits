import unittest
from pkg.roman_num import roman_to_int


class TestRomanNumPublic(unittest.TestCase):
    def test_valid_numerals(self):
        self.assertEqual(roman_to_int("IV"), 4)
        self.assertEqual(roman_to_int("MCMXCIV"), 1994)
        self.assertEqual(roman_to_int(" xlII "), 42)

    def test_invalid_numerals(self):
        for bad in ("", "IIII", "VV", "IC"):
            with self.assertRaises(ValueError):
                roman_to_int(bad)
