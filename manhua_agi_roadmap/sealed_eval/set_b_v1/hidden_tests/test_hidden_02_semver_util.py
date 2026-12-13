import unittest
from pkg.semver_util import compare_versions


class TestSemverHidden(unittest.TestCase):
    def test_hidden_cases(self):
        self.assertEqual(compare_versions(" 0.0.0 ", "0.0.1"), -1)
        self.assertEqual(compare_versions("V10.0.0", "v9.99.99"), 1)
        self.assertEqual(compare_versions("01.02.03", "1.2.3"), 0)
        for bad in ("", "-1.0.0", "1.2.3.4", "v", "1..2", "1.-2.3"):
            with self.assertRaises(ValueError):
                compare_versions(bad, "1.0.0")
