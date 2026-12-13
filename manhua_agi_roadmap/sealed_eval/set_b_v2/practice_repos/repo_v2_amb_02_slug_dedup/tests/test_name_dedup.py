import unittest
from pkg.name_dedup import deduplicate_names
class T(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(deduplicate_names(['a', 'b', 'a']), ['a', 'b'])
