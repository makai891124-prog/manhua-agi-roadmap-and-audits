import unittest
from pkg.path_norm import normalize_posix_path


class TestPathNormHidden(unittest.TestCase):
    def test_hidden_roots_and_nul(self):
        self.assertEqual(normalize_posix_path("/"), "/")
        self.assertEqual(normalize_posix_path("///"), "/")
        self.assertEqual(normalize_posix_path("/.."), "/")
        self.assertEqual(normalize_posix_path("././."), ".")
        self.assertEqual(normalize_posix_path("a/../../b"), "../b")
        self.assertEqual(normalize_posix_path("a/b/../../../c"), "../c")
        with self.assertRaises(ValueError):
            normalize_posix_path("/a/\x00b")
