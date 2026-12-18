import unittest

from agent import audit


class TestDatabaseDefaultCredentialAudit(unittest.TestCase):
    def test_flags_internet_facing_default_creds(self):
        findings = audit([{"name": "d1", "username": "admin", "password": "admin", "is_internet_facing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_custom_creds(self):
        findings = audit([{"name": "d1", "username": "svc_app", "password": "s3cr3t", "is_internet_facing": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_default_creds(self):
        findings = audit([{"name": "d1", "username": "root", "password": "root", "is_internet_facing": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
