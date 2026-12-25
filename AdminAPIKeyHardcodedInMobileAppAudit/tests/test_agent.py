import unittest

from agent import audit


class TestAdminAPIKeyHardcodedInMobileAppAudit(unittest.TestCase):
    def test_flags_admin_key(self):
        findings = audit([{"name": "a1", "embedded_key_scope": "admin", "key_is_obfuscated": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_read_only_key(self):
        findings = audit([{"name": "a1", "embedded_key_scope": "read", "key_is_obfuscated": False}])
        self.assertEqual(findings, [])

    def test_medium_for_unobfuscated_write_key(self):
        findings = audit([{"name": "a1", "embedded_key_scope": "write", "key_is_obfuscated": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
