import unittest
from pkg.cron_match import expand_cron_field


class TestCronMatch(unittest.TestCase):
    def test_step_and_ranges(self) -> None:
        self.assertEqual(expand_cron_field("*/15", 0, 59), [0, 15, 30, 45])
        self.assertEqual(expand_cron_field("1-5/2,10,4-6", 0, 23), [1, 3, 4, 5, 6, 10])

    def test_invalid_tokens(self) -> None:
        with self.assertRaises(ValueError):
            expand_cron_field("5-2", 0, 10)
        with self.assertRaises(ValueError):
            expand_cron_field("*/0", 0, 10)


if __name__ == "__main__":
    unittest.main()
