import unittest
from pkg.syntax_balance import validate_brackets


class TestSyntaxBalanceHidden(unittest.TestCase):
    def test_escaped_backslash_before_quote_and_unclosed_quote(self) -> None:
        # Escaped backslash '\\' before closing '"' so ')' matches '('
        self.assertEqual(validate_brackets(r'("\\")'), (True, None))
        self.assertEqual(validate_brackets('("unclosed)'), (False, 1))
        self.assertEqual(validate_brackets(""), (True, None))
        self.assertEqual(validate_brackets("]"), (False, 0))
        self.assertEqual(validate_brackets("((())"), (False, 0))

    def test_non_string_raises(self) -> None:
        with self.assertRaises(ValueError):
            validate_brackets(123)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
