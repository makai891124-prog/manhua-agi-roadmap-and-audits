import unittest
from pkg.cron_match import expand_cron_field


class TestCronMatchHidden(unittest.TestCase):
    def test_dedup_bounds_and_whitespace(self) -> None:
        self.assertEqual(expand_cron_field(" 6 , 2-4 , 3-5/2 ", 1, 7), [2, 3, 4, 5, 6])
        self.assertEqual(expand_cron_field("*", 1, 3), [1, 2, 3])
        self.assertEqual(expand_cron_field("1-5/10", 1, 5), [1])

    def test_edge_errors(self) -> None:
        for bad in ["", "   ", "1,,2", "1,", "0", "8", "1-8", "2/2", "1-5/2/3", "a-b", "1--3"]:
            with self.assertRaises(ValueError):
                expand_cron_field(bad, 1, 7)
        with self.assertRaises(ValueError):
            expand_cron_field("*", 10, 5)
        with self.assertRaises(ValueError):
            expand_cron_field("*", False, 5)


if __name__ == "__main__":
    unittest.main()
