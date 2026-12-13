import unittest
from pkg.dep_order import resolve_build_order


class TestDepOrder(unittest.TestCase):
    def test_lexicographic_order_and_implicit_prereq(self) -> None:
        deps = {"app": ["ui", "core"], "ui": ["core"], "docs": []}
        self.assertEqual(resolve_build_order(deps), ["core", "docs", "ui", "app"])

    def test_cycle_raises(self) -> None:
        with self.assertRaises(ValueError):
            resolve_build_order({"a": ["b"], "b": ["a"]})


if __name__ == "__main__":
    unittest.main()
