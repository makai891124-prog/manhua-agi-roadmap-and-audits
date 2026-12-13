import unittest
from pkg.kv_config import parse_kv_config


class TestKvConfigHidden(unittest.TestCase):
    def test_hidden_quotes_empty_val_and_empty_key(self):
        cfg = "empty = \"\"\nsingle = 'foo bar'\n   \n  ; indented comment\nnum = 42  \n"
        self.assertEqual(parse_kv_config(cfg), {"empty": "", "single": "foo bar", "num": "42"})
        with self.assertRaises(ValueError):
            parse_kv_config(" = value")
        with self.assertRaises(ValueError):
            parse_kv_config("k = 1\nk = 1\n")
