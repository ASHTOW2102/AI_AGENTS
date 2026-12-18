import unittest

from agent import audit


class TestAPIKeyScopeOverreachAudit(unittest.TestCase):
    def test_flags_unused_admin_scope(self):
        findings = audit([{"label": "k1", "granted_scopes": ["admin", "read"], "used_scopes": ["read"]}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fully_used(self):
        findings = audit([{"label": "k1", "granted_scopes": ["read"], "used_scopes": ["read"]}])
        self.assertEqual(findings, [])

    def test_medium_for_unused_nonadmin_scope(self):
        findings = audit([{"label": "k1", "granted_scopes": ["read", "write"], "used_scopes": ["read"]}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
