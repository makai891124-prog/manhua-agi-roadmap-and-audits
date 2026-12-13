import unittest
from pkg.dict_flatten import flatten_dict


class TestDictFlattenHidden(unittest.TestCase):
    def test_hidden_4_levels_empty_and_immutability(self):
        self.assertEqual(flatten_dict({}), {})
        orig = {"k1": {"k2": {"k3": {"k4": None, "flag": False}}}, "empty": {"sub": {}}}
        res = flatten_dict(orig)
        self.assertEqual(res, {"k1.k2.k3.k4": None, "k1.k2.k3.flag": False, "empty.sub": {}})
        self.assertIn("k1", orig)
        self.assertIn("k2", orig["k1"])
