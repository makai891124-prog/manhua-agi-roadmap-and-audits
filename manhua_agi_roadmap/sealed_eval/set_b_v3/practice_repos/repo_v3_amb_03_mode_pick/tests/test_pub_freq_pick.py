import unittest
from pkg.freq_pick import most_common_key


class TestFreqPickPublic(unittest.TestCase):
    def test_unique_mode(self):
        self.assertEqual(most_common_key(["a", "b", "a"]), "a")
