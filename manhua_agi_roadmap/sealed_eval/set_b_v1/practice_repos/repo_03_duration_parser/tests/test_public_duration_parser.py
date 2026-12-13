import unittest
from pkg.duration_parser import parse_duration_seconds


class TestDurationParserPublic(unittest.TestCase):
    def test_compound_durations(self):
        self.assertEqual(parse_duration_seconds("1h 30m 15s"), 5415)
        self.assertEqual(parse_duration_seconds("2h45s"), 7245)
        self.assertEqual(parse_duration_seconds("45m"), 2700)

    def test_invalid_durations(self):
        for bad in ("", "10x", "1h 2h"):
            with self.assertRaises(ValueError):
                parse_duration_seconds(bad)
