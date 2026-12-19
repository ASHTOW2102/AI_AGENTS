import unittest

from agent import audit


class TestExportedDataAnonymizationGapAudit(unittest.TestCase):
    def test_flags_external_export_with_identifiers(self):
        findings = audit([{"name": "e1", "fields": ["email", "age"], "is_external_export": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_anonymized_export(self):
        findings = audit([{"name": "e1", "fields": ["age", "region"], "is_external_export": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_export(self):
        findings = audit([{"name": "e1", "fields": ["email"], "is_external_export": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
