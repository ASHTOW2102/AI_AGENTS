import unittest
from agent import audit


class SearchQuerySyntaxInjectionAuditTests(unittest.TestCase):

    def test_unescaped(self):
        self.assertTrue(audit({"builds_query_via_string_interpolation": True, "escapes_reserved_characters": False}))

    def test_ok(self):
        self.assertFalse(audit({"builds_query_via_string_interpolation": True, "escapes_reserved_characters": True}))
