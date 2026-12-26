import unittest

from agent import audit


class TestDataExportEncryptionAtRestGapAudit(unittest.TestCase):
    def test_flags_sensitive_unencrypted_export(self):
        findings = audit([{"name": "e1", "encrypted_at_rest": False, "contains_sensitive_data": True, "retention_days": 30}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_encrypted(self):
        findings = audit([{"name": "e1", "encrypted_at_rest": True, "contains_sensitive_data": True, "retention_days": 30}])
        self.assertEqual(findings, [])

    def test_medium_for_nonsensitive_unencrypted_export(self):
        findings = audit([{"name": "e1", "encrypted_at_rest": False, "contains_sensitive_data": False, "retention_days": 30}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_zero_retention(self):
        findings = audit([{"name": "e1", "encrypted_at_rest": False, "contains_sensitive_data": True, "retention_days": 0}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
