import unittest
from decimal import Decimal
from pkg.tax_brackets import compute_progressive_tax


class TestTaxBracketsHidden(unittest.TestCase):
    def test_half_up_rounding_and_capped_brackets(self) -> None:
        # 100.05 * 0.10 = 10.005 -> ROUND_HALF_UP -> 10.01
        self.assertEqual(compute_progressive_tax("100.05", [(None, "0.10")]), Decimal("10.01"))
        # Capped final bracket (no tax above 1000)
        self.assertEqual(compute_progressive_tax("1500", [("1000", "0.15")]), Decimal("150.00"))

    def test_reject_invalid_inputs(self) -> None:
        for bad_amt in [True, 100.5, "NaN", "Infinity", "-0.01"]:
            with self.assertRaises(ValueError):
                compute_progressive_tax(bad_amt, [(None, "0.1")])  # type: ignore[arg-type]
        for bad_b in [
            [],
            [("0", "0.1")],
            [("500", "0.1"), ("500", "0.2")],
            [("500", "1.1")],
            [("500", "-0.05")],
        ]:
            with self.assertRaises(ValueError):
                compute_progressive_tax("100", bad_b)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
