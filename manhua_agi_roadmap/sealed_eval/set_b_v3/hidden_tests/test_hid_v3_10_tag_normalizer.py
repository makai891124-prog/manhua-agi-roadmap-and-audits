import unittest
from pkg.tag_normalizer import canonicalize_tags


class TestTagNormalizerHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(canonicalize_tags([]), [])
        self.assertEqual(canonicalize_tags(["  ", "\n\t"]), [])
        self.assertEqual(canonicalize_tags(("Zebra", "apple", "zebra", "MANGO")), ["zebra", "apple", "mango"])
        for bad in (None, "abc", ["a", None], [True]):
            with self.assertRaises(ValueError):
                canonicalize_tags(bad)
