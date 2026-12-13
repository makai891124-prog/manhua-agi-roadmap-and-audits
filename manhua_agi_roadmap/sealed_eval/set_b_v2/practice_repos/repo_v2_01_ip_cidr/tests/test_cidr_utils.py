import unittest
from pkg.cidr_utils import is_ip_in_cidr


class TestCidrUtils(unittest.TestCase):
    def test_slash_20_and_26(self) -> None:
        self.assertTrue(is_ip_in_cidr("10.0.15.254", "10.0.0.0/20"))
        self.assertFalse(is_ip_in_cidr("10.0.16.0", "10.0.0.0/20"))
        self.assertTrue(is_ip_in_cidr("192.168.1.127", "192.168.1.64/26"))
        self.assertFalse(is_ip_in_cidr("192.168.1.128", "192.168.1.64/26"))

    def test_invalid_inputs(self) -> None:
        with self.assertRaises(ValueError):
            is_ip_in_cidr("192.168.1.300", "192.168.1.0/24")
        with self.assertRaises(ValueError):
            is_ip_in_cidr("10.0.0.1", "10.0.0.0/33")


if __name__ == "__main__":
    unittest.main()
