import unittest
from pkg.dep_order import resolve_build_order


class TestDepOrderHidden(unittest.TestCase):
    def test_empty_dups_and_diamond(self) -> None:
        self.assertEqual(resolve_build_order({}), [])
        deps = {
            "d": ["b", "c", "b"],
            "c": ["a"],
            "b": ["a", "a"],
            "e": [],
        }
        self.assertEqual(resolve_build_order(deps), ["a", "b", "c", "d", "e"])

    def test_self_cycle_and_partial_cycle(self) -> None:
        with self.assertRaises(ValueError):
            resolve_build_order({"x": ["x"]})
        with self.assertRaises(ValueError):
            resolve_build_order({"ok": [], "a": ["b"], "b": ["c"], "c": ["a"]})


if __name__ == "__main__":
    unittest.main()
