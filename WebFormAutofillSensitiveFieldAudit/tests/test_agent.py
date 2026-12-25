import unittest

from agent import audit


class TestWebFormAutofillSensitiveFieldAudit(unittest.TestCase):
    def test_flags_shared_device_sensitive_field(self):
        findings = audit([{"name": "ssn", "is_sensitive": True, "autocomplete_disabled": False, "is_shared_device_context": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_disabled(self):
        findings = audit([{"name": "ssn", "is_sensitive": True, "autocomplete_disabled": True, "is_shared_device_context": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_shared_context(self):
        findings = audit([{"name": "ssn", "is_sensitive": True, "autocomplete_disabled": False, "is_shared_device_context": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_non_sensitive_field(self):
        findings = audit([{"name": "city", "is_sensitive": False, "autocomplete_disabled": False, "is_shared_device_context": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
