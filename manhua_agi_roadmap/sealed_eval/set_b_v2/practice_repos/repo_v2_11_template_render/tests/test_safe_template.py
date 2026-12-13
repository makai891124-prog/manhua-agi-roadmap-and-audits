import unittest
from pkg.safe_template import render_placeholders


class TestSafeTemplate(unittest.TestCase):
    def test_single_pass_and_whitespace(self) -> None:
        self.assertEqual(
            render_placeholders("Hi {{ name }}, next={{ b }}", {"name": "{{ b }}", "b": "WORLD"}),
            "Hi {{ b }}, next=WORLD",
        )
        self.assertEqual(
            render_placeholders(r"Literal \{{x\}} and {{ x }}", {"x": "42"}),
            "Literal {{x}} and 42",
        )

    def test_strict_and_non_strict_missing(self) -> None:
        with self.assertRaises(KeyError):
            render_placeholders("{{ missing }}", {}, strict=True)
        self.assertEqual(render_placeholders("{{ missing }}", {}, strict=False), "{{ missing }}")


if __name__ == "__main__":
    unittest.main()
