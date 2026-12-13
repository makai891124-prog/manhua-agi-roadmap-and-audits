import unittest
from pkg.dict_flatten import flatten_dict


class TestDictFlattenPublic(unittest.TestCase):
    def test_deep_nesting_and_empty_subdict(self):
        nested = {"a": {"b": {"c": 1}}, "d": {}, "x": [1, 2]}
        self.assertEqual(flatten_dict(nested), {"a.b.c": 1, "d": {}, "x": [1, 2]})
        self.assertEqual(flatten_dict(nested, sep="/"), {"a/b/c": 1, "d": {}, "x": [1, 2]})
