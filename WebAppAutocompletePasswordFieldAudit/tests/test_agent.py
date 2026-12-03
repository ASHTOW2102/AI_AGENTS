import unittest
from agent import audit


class WebAppAutocompletePasswordFieldAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"field_type": "password", "autocomplete_attribute": "on"}))

    def test_ok(self):
        self.assertFalse(audit({"field_type": "password", "autocomplete_attribute": "current-password"}))
