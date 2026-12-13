import unittest
from pkg.duration_parser import parse_duration_seconds


class TestDurationParserHidden(unittest.TestCase):
    def test_hidden_case_and_rejection(self):
        self.assertEqual(parse_duration_seconds("0h 0m 0s"), 0)
        self.assertEqual(parse_duration_seconds("1H 2M 3S"), 3723)
        self.assertEqual(parse_duration_seconds("  10m   5s "), 605)
        for bad in ("   ", "-5m", "1.5h", "5m 10", "2d", "3m 4m"):
            with self.assertRaises(ValueError):
                parse_duration_seconds(bad)
