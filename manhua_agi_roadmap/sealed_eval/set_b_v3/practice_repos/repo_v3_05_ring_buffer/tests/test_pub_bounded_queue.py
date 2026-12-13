import unittest
from pkg.bounded_queue import apply_ring_ops


class TestBoundedQueuePublic(unittest.TestCase):
    def test_overflow_and_fifo_pop(self):
        ops = [
            ("push", "a"),
            ("push", "b"),
            ("push", "c"),
            ("push", "d"),
            ("pop", None),
            ("push", "e"),
        ]
        self.assertEqual(apply_ring_ops(3, ops), ["c", "d", "e"])

    def test_invalid_capacity_and_op(self):
        with self.assertRaises(ValueError):
            apply_ring_ops(0, [])
        with self.assertRaises(ValueError):
            apply_ring_ops(2, [("peek", None)])
