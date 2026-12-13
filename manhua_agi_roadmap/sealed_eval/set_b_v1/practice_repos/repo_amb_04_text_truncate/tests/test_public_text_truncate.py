import unittest
from pkg.text_truncate import truncate_label


class TestTextTruncatePublic(unittest.TestCase):
    def test_short_text_unchanged(self):
        self.assertEqual(truncate_label("hello", 10), "hello")
