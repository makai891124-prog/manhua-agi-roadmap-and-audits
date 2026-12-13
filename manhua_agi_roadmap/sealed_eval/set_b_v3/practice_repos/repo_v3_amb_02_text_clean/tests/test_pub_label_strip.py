import unittest
from pkg.label_strip import clean_caption


class TestLabelStripPublic(unittest.TestCase):
    def test_strip(self):
        self.assertEqual(clean_caption("  Hello  "), "Hello")
