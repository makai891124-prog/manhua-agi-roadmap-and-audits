import unittest
from pkg.bounded_queue import apply_ring_ops


class TestBoundedQueueHidden(unittest.TestCase):
    def test_hidden_edges(self):
        self.assertEqual(apply_ring_ops(1, [("push", 1), ("push", 2), ("push", 3)]), [3])
        self.assertEqual(apply_ring_ops(2, [("pop", None), ("pop", None), ("push", 9)]), [9])
        self.assertEqual(apply_ring_ops(2, []), [])
        self.assertEqual(apply_ring_ops(2, [("push", 1), ("pop", None), ("push", 2), ("push", 3)]), [2, 3])
        for bad_cap in (0, -1, True, False, 2.5, "2"):
            with self.assertRaises(ValueError):
                apply_ring_ops(bad_cap, [])
        for bad_ops in (None, [("only_one",)], [("bad", 1)], "push"):
            with self.assertRaises(ValueError):
                apply_ring_ops(2, bad_ops)
