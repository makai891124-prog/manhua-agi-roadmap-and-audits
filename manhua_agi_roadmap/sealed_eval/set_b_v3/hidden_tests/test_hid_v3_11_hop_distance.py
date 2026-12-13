import unittest
from pkg.hop_distance import shortest_hop_count


class TestHopDistanceHidden(unittest.TestCase):
    def test_hidden_edges(self):
        edges = [("n1", "n1"), ("n1", "n2"), ("n2", "n1"), ("n2", "n3"), ("n3", "n4"), ("n1", "n4")]
        self.assertEqual(shortest_hop_count(edges, "n1", "n4"), 1)
        self.assertEqual(shortest_hop_count(edges, "n4", "n2"), 2)
        self.assertEqual(shortest_hop_count([], "A", "B"), -1)
        for bad_e, bad_s, bad_t in (
            ([("A",)], "A", "B"),
            ([("A", "")], "A", "B"),
            ([(1, "B")], "A", "B"),
            ("AB", "A", "B"),
            ([], "A", ""),
            ([], None, "B"),
        ):
            with self.assertRaises(ValueError):
                shortest_hop_count(bad_e, bad_s, bad_t)
