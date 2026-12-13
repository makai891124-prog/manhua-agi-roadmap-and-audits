import unittest
from pkg.safe_template import render_placeholders


class TestSafeTemplateHidden(unittest.TestCase):
    def test_empty_text_and_multiple_substitutions(self) -> None:
        self.assertEqual(render_placeholders("", {"a": "1"}), "")
        self.assertEqual(render_placeholders("plain text {single}", {}), "plain text {single}")
        self.assertEqual(
            render_placeholders("{{a}}-{{ b }}-{{a}}", {"a": "1", "b": "{{a}}"}),
            "1-{{a}}-1",
        )

    def test_malformed_placeholders(self) -> None:
        for bad in ["hello {{ unclosed", "{{}}", "{{   }}"]:
            with self.assertRaises(ValueError):
                render_placeholders(bad, {"unclosed": "x"}, strict=False)
        with self.assertRaises(ValueError):
            render_placeholders(123, {})  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
