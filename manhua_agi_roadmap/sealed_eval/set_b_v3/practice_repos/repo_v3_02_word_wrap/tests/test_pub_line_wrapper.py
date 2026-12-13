import unittest
from pkg.line_wrapper import wrap_paragraph


class TestLineWrapperPublic(unittest.TestCase):
    def test_basic_greedy_wrap(self):
        self.assertEqual(
            wrap_paragraph("the quick brown fox jumps", 10),
            ["the quick", "brown fox", "jumps"],
        )

    def test_long_word_and_validation(self):
        self.assertEqual(wrap_paragraph("hi supercalifragilistic ok", 6), ["hi", "supercalifragilistic", "ok"])
        with self.assertRaises(ValueError):
            wrap_paragraph("hello", 0)
