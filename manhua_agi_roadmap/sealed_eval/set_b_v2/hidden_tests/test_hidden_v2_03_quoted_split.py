import unittest
from pkg.quoted_split import split_quoted_fields


class TestQuotedSplitHidden(unittest.TestCase):
    def test_empty_spaces_and_custom_delim(self) -> None:
        self.assertEqual(split_quoted_fields(""), [])
        self.assertEqual(split_quoted_fields("\r\n"), [])
        self.assertEqual(split_quoted_fields(","), ["", ""])
        self.assertEqual(split_quoted_fields(' a ;"b;c"; ', delimiter=";"), [" a ", "b;c", " "])
        self.assertEqual(split_quoted_fields('""'), [""])
        self.assertEqual(split_quoted_fields('""""'), ['"'])

    def test_malformed_and_bad_delimiter(self) -> None:
        for bad_line in ['"abc"def,1', 'a"b,c', '"a""']:
            with self.assertRaises(ValueError):
                split_quoted_fields(bad_line)
        for bad_delim in ["", "::", '"', "\n"]:
            with self.assertRaises(ValueError):
                split_quoted_fields("a,b", delimiter=bad_delim)


if __name__ == "__main__":
    unittest.main()
