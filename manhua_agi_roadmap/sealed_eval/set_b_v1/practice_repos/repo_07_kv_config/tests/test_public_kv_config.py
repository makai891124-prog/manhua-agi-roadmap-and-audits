import unittest
from pkg.kv_config import parse_kv_config


class TestKvConfigPublic(unittest.TestCase):
    def test_comments_equals_in_value_and_quotes(self):
        cfg = """
        # hash comment
        ; semicolon comment
        token = abc=def==
        label = "hello world"
        """
        self.assertEqual(parse_kv_config(cfg), {"token": "abc=def==", "label": "hello world"})

    def test_duplicate_and_malformed(self):
        with self.assertRaises(ValueError):
            parse_kv_config("a = 1\na = 2\n")
        with self.assertRaises(ValueError):
            parse_kv_config("no_equals_line")
