import unittest
from pkg.semver_util import compare_versions


class TestSemverPublic(unittest.TestCase):
    def test_numeric_and_v_prefix(self):
        self.assertEqual(compare_versions("1.10.0", "1.2.0"), 1)
        self.assertEqual(compare_versions("v2.0.1", "2.0.1"), 0)
        self.assertEqual(compare_versions("0.9.9", "1.0.0"), -1)

    def test_invalid_rejected(self):
        with self.assertRaises(ValueError):
            compare_versions("1.2", "1.2.0")
        with self.assertRaises(ValueError):
            compare_versions("1.a.0", "1.0.0")
