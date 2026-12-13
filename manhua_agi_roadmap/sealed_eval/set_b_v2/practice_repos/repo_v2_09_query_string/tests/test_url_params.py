import unittest
from pkg.url_params import parse_query_string


class TestUrlParams(unittest.TestCase):
    def test_repeated_keys_and_percent_decoding(self) -> None:
        self.assertEqual(
            parse_query_string("?tag=a+b&tag=c%2Fd&flag&&eq=x%3Dy"),
            {"tag": ["a b", "c/d"], "flag": [""], "eq": ["x=y"]},
        )

    def test_malformed_escape(self) -> None:
        with self.assertRaises(ValueError):
            parse_query_string("k=%2G")


if __name__ == "__main__":
    unittest.main()
