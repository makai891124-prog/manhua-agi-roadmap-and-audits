import unittest
from pkg.url_params import parse_query_string


class TestUrlParamsHidden(unittest.TestCase):
    def test_utf8_multibyte_empty_and_equals_in_val(self) -> None:
        self.assertEqual(parse_query_string(""), {})
        self.assertEqual(parse_query_string("?"), {})
        # UTF-8 for "中" is %E4%B8%AD
        self.assertEqual(parse_query_string("city=%E4%B8%AD%E6%96%87&expr=a=b=c"), {"city": ["中文"], "expr": ["a=b=c"]})
        self.assertEqual(parse_query_string("a%20b=1+2"), {"a b": ["1 2"]})

    def test_invalid_escapes_and_utf8(self) -> None:
        for bad in ["a=%2", "a=%", "a=%FF%FE", "%ZZ=1"]:
            with self.assertRaises(ValueError):
                parse_query_string(bad)
        with self.assertRaises(ValueError):
            parse_query_string(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
