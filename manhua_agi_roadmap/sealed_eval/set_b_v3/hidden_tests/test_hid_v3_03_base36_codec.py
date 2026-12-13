import unittest
from pkg.base36_codec import base36_to_int, int_to_base36


class TestBase36CodecHidden(unittest.TestCase):
    def test_hidden_edges(self):
        for v in (0, 1, -1, 35, -35, 36, -36, 1295, -1296, 987654321, -987654321):
            enc = int_to_base36(v)
            self.assertEqual(base36_to_int(enc), v)
            self.assertEqual(base36_to_int(enc.lower()), v)
        self.assertEqual(base36_to_int("000"), 0)
        for bad_n in (True, False, 3.14, "10", None):
            with self.assertRaises(ValueError):
                int_to_base36(bad_n)
        for bad_s in ("", "   ", "-", "+", "--1", "12_3", "1 2", "1.5", None, 10):
            with self.assertRaises(ValueError):
                base36_to_int(bad_s)
