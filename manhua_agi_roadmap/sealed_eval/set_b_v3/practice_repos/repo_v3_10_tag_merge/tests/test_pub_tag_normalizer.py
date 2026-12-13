import unittest
from pkg.tag_normalizer import canonicalize_tags


class TestTagNormalizerPublic(unittest.TestCase):
    def test_order_whitespace_and_case(self):
        raw = ["  Alpha ", "beta", "ALPHA", "   ", "Beta   Two", "beta\ttwo"]
        self.assertEqual(canonicalize_tags(raw), ["alpha", "beta", "beta two"])
        self.assertEqual(raw[0], "  Alpha ")

    def test_reject_non_string_element(self):
        with self.assertRaises(ValueError):
            canonicalize_tags(["ok", 123])
