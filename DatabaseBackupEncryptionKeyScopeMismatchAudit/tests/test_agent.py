import unittest

from agent import audit


class TestDatabaseBackupEncryptionKeyScopeMismatchAudit(unittest.TestCase):
    def test_sensitive_wide_key_access_is_high(self):
        findings = audit([{
            "backup_name": "customers-db-nightly",
            "backup_encryption_key_principal_count": 20,
            "live_database_access_principal_count": 5,
            "contains_sensitive_data": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_scopes_match(self):
        findings = audit([{
            "backup_name": "customers-db-nightly",
            "backup_encryption_key_principal_count": 5,
            "live_database_access_principal_count": 5,
            "contains_sensitive_data": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
