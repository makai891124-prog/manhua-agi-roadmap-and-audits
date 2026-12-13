import unittest
from pkg.quoted_split import split_quoted_fields


class TestQuotedSplit(unittest.TestCase):
    def test_quoted_delimiter_and_escaped_quotes(self) -> None:
        self.assertEqual(
            split_quoted_fields('id,"Smith, Jane","said ""hi""",42\r\n'),
            ["id", "Smith, Jane", 'said "hi"', "42"],
        )
        self.assertEqual(split_quoted_fields("a,b,"), ["a", "b", ""])

    def test_unclosed_quote_raises(self) -> None:
        with self.assertRaises(ValueError):
            split_quoted_fields('a,"unclosed')


if __name__ == "__main__":
    unittest.main()
