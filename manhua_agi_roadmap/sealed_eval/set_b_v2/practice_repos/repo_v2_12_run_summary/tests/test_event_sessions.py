import unittest
from pkg.event_sessions import group_sessions


class TestEventSessions(unittest.TestCase):
    def test_chaining_exact_gap_and_non_mutating(self) -> None:
        raw = [130, 100, 120, 110, 200]
        snap = list(raw)
        self.assertEqual(group_sessions(raw, max_gap=10), [(100, 130, 4), (200, 200, 1)])
        self.assertEqual(raw, snap)

    def test_validation(self) -> None:
        with self.assertRaises(ValueError):
            group_sessions([1, 2], max_gap=-1)


if __name__ == "__main__":
    unittest.main()
