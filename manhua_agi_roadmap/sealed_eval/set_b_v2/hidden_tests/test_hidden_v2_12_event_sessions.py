import unittest
from pkg.event_sessions import group_sessions


class TestEventSessionsHidden(unittest.TestCase):
    def test_zero_gap_duplicates_negatives_and_empty(self) -> None:
        self.assertEqual(group_sessions([], max_gap=0), [])
        self.assertEqual(group_sessions((5, 5, 6, 6, 6), max_gap=0), [(5, 5, 2), (6, 6, 3)])
        self.assertEqual(group_sessions([-20, -15, -5, 0], max_gap=5), [(-20, -15, 2), (-5, 0, 2)])

    def test_reject_bool_and_float(self) -> None:
        for bad_ts, bad_gap in [
            ([], -5),
            ([], True),
            ([1, True], 5),
            ([1, 2.5], 5),
            ([1, "2"], 5),
        ]:
            with self.assertRaises(ValueError):
                group_sessions(bad_ts, max_gap=bad_gap)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
