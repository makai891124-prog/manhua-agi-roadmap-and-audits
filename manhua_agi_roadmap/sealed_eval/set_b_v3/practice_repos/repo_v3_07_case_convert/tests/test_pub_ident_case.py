import unittest
from pkg.ident_case import camel_to_snake


class TestIdentCasePublic(unittest.TestCase):
    def test_acronyms_and_pascal(self):
        self.assertEqual(camel_to_snake("HTTPServer"), "http_server")
        self.assertEqual(camel_to_snake("parseXMLDoc"), "parse_xml_doc")
        self.assertEqual(camel_to_snake("v2Beta"), "v2_beta")

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            camel_to_snake("   ")
