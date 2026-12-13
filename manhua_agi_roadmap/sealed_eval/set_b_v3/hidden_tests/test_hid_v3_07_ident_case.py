import unittest
from pkg.ident_case import camel_to_snake


class TestIdentCaseHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(camel_to_snake("HTMLParser"), "html_parser")
        self.assertEqual(camel_to_snake("getHTTPResponseCode"), "get_http_response_code")
        self.assertEqual(camel_to_snake("userID"), "user_id")
        self.assertEqual(camel_to_snake("already_snake"), "already_snake")
        self.assertEqual(camel_to_snake("  Foo--Bar  "), "foo_bar")
        self.assertEqual(camel_to_snake("API"), "api")
        for bad in ("", "   ", "___", "---", None, 42):
            with self.assertRaises(ValueError):
                camel_to_snake(bad)
