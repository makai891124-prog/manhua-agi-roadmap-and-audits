import unittest
from pkg.rle_codec import rle_decode, rle_encode


class TestRleCodecPublic(unittest.TestCase):
    def test_encode_and_multidigit_decode(self):
        self.assertEqual(rle_encode("AAABBC"), "3A2B1C")
        self.assertEqual(rle_decode("12A2b"), "AAAAAAAAAAAAbb")
        self.assertEqual(rle_encode(""), "")
        self.assertEqual(rle_decode(""), "")

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            rle_encode("A1B")
        with self.assertRaises(ValueError):
            rle_decode("0A")
        with self.assertRaises(ValueError):
            rle_decode("A3")
