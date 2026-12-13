import unittest
from pkg.line_wrapper import wrap_paragraph


class TestLineWrapperHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(wrap_paragraph("", 10), [])
        self.assertEqual(wrap_paragraph("   \n\t  ", 5), [])
        self.assertEqual(wrap_paragraph("ab   cd\nef", 5), ["ab cd", "ef"])
        self.assertEqual(wrap_paragraph("exact", 5), ["exact"])
        self.assertEqual(wrap_paragraph("a b c", 1), ["a", "b", "c"])
        for bad_t, bad_w in (("ok", -3), ("ok", True), ("ok", 3.5), (None, 5), (123, 5)):
            with self.assertRaises(ValueError):
                wrap_paragraph(bad_t, bad_w)
