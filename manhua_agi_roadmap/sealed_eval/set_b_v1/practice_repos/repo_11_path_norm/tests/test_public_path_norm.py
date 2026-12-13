import unittest
from pkg.path_norm import normalize_posix_path


class TestPathNormPublic(unittest.TestCase):
    def test_absolute_and_relative(self):
        self.assertEqual(normalize_posix_path("/a/b/../c//./"), "/a/c")
        self.assertEqual(normalize_posix_path("/../../x"), "/x")
        self.assertEqual(normalize_posix_path("a/b/../../"), ".")
        self.assertEqual(normalize_posix_path("../a/b/.."), "../a")

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            normalize_posix_path("")
