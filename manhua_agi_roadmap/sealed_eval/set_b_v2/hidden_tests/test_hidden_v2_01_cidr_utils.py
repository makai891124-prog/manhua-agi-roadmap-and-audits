import unittest
from pkg.cidr_utils import is_ip_in_cidr


class TestCidrUtilsHidden(unittest.TestCase):
    def test_extremes_and_whitespace(self) -> None:
        self.assertTrue(is_ip_in_cidr(" 255.255.255.255 ", " 0.0.0.0/0 "))
        self.assertTrue(is_ip_in_cidr("172.16.4.9", "172.16.4.9/32"))
        self.assertFalse(is_ip_in_cidr("172.16.4.10", "172.16.4.9/32"))
        # Non-canonical host bits in network part of CIDR should be masked out
        self.assertTrue(is_ip_in_cidr("10.20.30.1", "10.20.30.99/24"))

    def test_leading_zeros_and_malformed(self) -> None:
        for bad_ip, bad_cidr in [
            ("01.0.0.1", "1.0.0.0/8"),
            ("1.2.3", "1.2.3.0/24"),
            ("1.2.3.4", "1.2.3.0/08"),
            ("1.2.3.4", "1.2.3.0"),
            ("1.2.3.4", "1.2.3.0/-1"),
            ("1.2.3.+4", "1.2.3.0/24"),
            ("1.2.3.4", "1.2.3.0/24/1"),
        ]:
            with self.assertRaises(ValueError):
                is_ip_in_cidr(bad_ip, bad_cidr)
        with self.assertRaises(ValueError):
            is_ip_in_cidr(None, "1.2.3.0/24")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
