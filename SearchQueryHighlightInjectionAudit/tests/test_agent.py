import unittest
from agent import audit


class SearchQueryHighlightInjectionAuditTests(unittest.TestCase):

    def test_unescaped(self):
        self.assertTrue(audit({"renders_raw_html": True, "escapes_matched_terms": False}))

    def test_ok(self):
        self.assertFalse(audit({"renders_raw_html": True, "escapes_matched_terms": True}))
