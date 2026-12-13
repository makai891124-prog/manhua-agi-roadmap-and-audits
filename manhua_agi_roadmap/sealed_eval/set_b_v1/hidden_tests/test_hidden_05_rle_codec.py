import unittest
from pkg.rle_codec import rle_decode, rle_encode


class TestRleCodecHidden(unittest.TestCase):
    def test_hidden_roundtrip_and_errors(self):
        self.assertEqual(rle_encode("z"), "1z")
        self.assertEqual(rle_decode("1z"), "z")
        self.assertEqual(rle_decode("100Z"), "Z" * 100)
        self.assertEqual(rle_decode(rle_encode("aaBBBa")), "aaBBBa")
        for bad_enc in ("12", "3!", "2A3", "-2A", "2 "):
            with self.assertRaises(ValueError):
                rle_decode(bad_enc)
        for bad_raw in ("hello world", "A_B", "αβ"):
            with self.assertRaises(ValueError):
                rle_encode(bad_raw)
