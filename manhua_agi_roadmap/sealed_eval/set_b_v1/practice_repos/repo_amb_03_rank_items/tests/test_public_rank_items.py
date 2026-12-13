import unittest
from pkg.rank_items import top_k_items


class TestRankItemsPublic(unittest.TestCase):
    def test_distinct_scores(self):
        self.assertEqual(top_k_items([("a", 10), ("b", 30), ("c", 20)], 2), ["b", "c"])
