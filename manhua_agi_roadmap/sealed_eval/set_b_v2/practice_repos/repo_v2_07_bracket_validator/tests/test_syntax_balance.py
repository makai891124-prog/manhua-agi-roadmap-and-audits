import unittest
from pkg.syntax_balance import validate_brackets


class TestSyntaxBalance(unittest.TestCase):
    def test_ignores_quoted_brackets_and_escapes(self) -> None:
        self.assertEqual(validate_brackets(r'fn("{[(") + [1, "\"]"]'), (True, None))

    def test_error_indices(self) -> None:
        self.assertEqual(validate_brackets("a + (b * [c)]"), (False, 11))
        self.assertEqual(validate_brackets("([abc)"), (False, 5))
        self.assertEqual(validate_brackets("x = ({a}"), (False, 4))


if __name__ == "__main__":
    unittest.main()
