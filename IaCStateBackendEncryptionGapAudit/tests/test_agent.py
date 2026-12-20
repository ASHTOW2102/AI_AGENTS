import unittest

from agent import audit


class TestIaCStateBackendEncryptionGapAudit(unittest.TestCase):
    def test_flags_secrets_unencrypted(self):
        findings = audit([{"name": "b1", "encrypted_at_rest": False, "state_contains_secrets": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_encrypted(self):
        findings = audit([{"name": "b1", "encrypted_at_rest": True, "state_contains_secrets": True}])
        self.assertEqual(findings, [])

    def test_medium_without_secrets(self):
        findings = audit([{"name": "b1", "encrypted_at_rest": False, "state_contains_secrets": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
