import unittest
from pkg.rational_calc import sum_fraction_strings


class TestRationalCalcPublic(unittest.TestCase):
    def test_exact_sum(self):
        self.assertEqual(sum_fraction_strings(["1/6", "1/3", "1/2"]), "1")
        self.assertEqual(sum_fraction_strings(["-2/4", "1/6"]), "-1/3")
        self.assertEqual(sum_fraction_strings([" 3 ", "-5/2"]), "1/2")

    def test_reject_invalid(self):
        with self.assertRaises(ValueError):
            sum_fraction_strings([])
        with self.assertRaises(ValueError):
            sum_fraction_strings(["1/0"])
        with self.assertRaises(ValueError):
            sum_fraction_strings(["0.5"])
