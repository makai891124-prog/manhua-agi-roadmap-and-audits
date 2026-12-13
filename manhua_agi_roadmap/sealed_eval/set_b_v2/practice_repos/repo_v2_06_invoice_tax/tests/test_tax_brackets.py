import unittest
from decimal import Decimal
from pkg.tax_brackets import compute_progressive_tax


class TestTaxBrackets(unittest.TestCase):
    def test_marginal_slices(self) -> None:
        brackets = [("1000", "0.10"), ("3000", "0.20"), (None, "0.30")]
        # 1000*0.10 + 2000*0.20 + 500*0.30 = 100 + 400 + 150 = 650.00
        self.assertEqual(compute_progressive_tax("3500", brackets), Decimal("650.00"))
        self.assertEqual(compute_progressive_tax("0", brackets), Decimal("0.00"))

    def test_validation(self) -> None:
        with self.assertRaises(ValueError):
            compute_progressive_tax("-10", [(None, "0.1")])
        with self.assertRaises(ValueError):
            compute_progressive_tax("100", [(None, "0.1"), ("500", "0.2")])


if __name__ == "__main__":
    unittest.main()
