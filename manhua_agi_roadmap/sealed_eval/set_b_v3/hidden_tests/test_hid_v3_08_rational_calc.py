import unittest
from pkg.rational_calc import sum_fraction_strings


class TestRationalCalcHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(sum_fraction_strings(["0/5"]), "0")
        self.assertEqual(sum_fraction_strings(["1/-3", "1/6"]), "-1/6")
        self.assertEqual(sum_fraction_strings(["+2/6", "+4/6"]), "1")
        self.assertEqual(sum_fraction_strings(["1/10", "2/10"]), "3/10")
        for bad in ([], [""], ["1/0"], ["0.25"], ["1/2/3"], ["1 / 2"], ["abc"], [1], "1/2", None):
            with self.assertRaises(ValueError, msg=f"Should reject {bad!r}"):
                sum_fraction_strings(bad)
