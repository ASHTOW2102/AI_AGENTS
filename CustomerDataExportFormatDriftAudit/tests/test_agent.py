import unittest

from agent import audit


class TestCustomerDataExportFormatDriftAudit(unittest.TestCase):
    def test_flags_missing_field(self):
        findings = audit([{"name": "e1", "missing_documented_fields": ["email"]}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_matching(self):
        findings = audit([{"name": "e1", "missing_documented_fields": [], "undocumented_new_fields": []}])
        self.assertEqual(findings, [])

    def test_medium_for_undocumented_field(self):
        findings = audit([{"name": "e1", "missing_documented_fields": [], "undocumented_new_fields": ["internal_id"]}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
