import unittest
from pkg.window_filter import filter_by_date
class T(unittest.TestCase):
    def test_aware(self):
        res = filter_by_date(['2026-01-02T10:00:00+00:00'], '2026-01-01T00:00:00+00:00', '2026-01-03T00:00:00+00:00')
        self.assertEqual(len(res), 1)
