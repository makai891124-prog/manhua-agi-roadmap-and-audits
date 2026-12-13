import unittest
from pkg.hop_distance import shortest_hop_count


class TestHopDistancePublic(unittest.TestCase):
    def test_shortest_path_with_cycles_and_undirected(self):
        edges = [("A", "B"), ("B", "C"), ("C", "D"), ("A", "D"), ("D", "E")]
        self.assertEqual(shortest_hop_count(edges, "A", "E"), 2)
        self.assertEqual(shortest_hop_count(edges, "E", "A"), 2)
        self.assertEqual(shortest_hop_count(edges, "A", "Z"), -1)

    def test_same_node_and_validation(self):
        self.assertEqual(shortest_hop_count([], "X", "X"), 0)
        with self.assertRaises(ValueError):
            shortest_hop_count([], "", "A")
