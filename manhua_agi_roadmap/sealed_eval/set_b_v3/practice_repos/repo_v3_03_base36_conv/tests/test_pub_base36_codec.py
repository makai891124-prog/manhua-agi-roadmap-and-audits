import unittest
from pkg.base36_codec import base36_to_int, int_to_base36


class TestBase36CodecPublic(unittest.TestCase):
    def test_encode(self):
        self.assertEqual(int_to_base36(0), "0")
        self.assertEqual(int_to_base36(35), "Z")
        self.assertEqual(int_to_base36(36), "10")
        self.assertEqual(int_to_base36(-71), "-1Z")

    def test_decode(self):
        self.assertEqual(base36_to_int("  -1z "), -71)
        self.assertEqual(base36_to_int("+10"), 36)
        with self.assertRaises(ValueError):
            base36_to_int("")
