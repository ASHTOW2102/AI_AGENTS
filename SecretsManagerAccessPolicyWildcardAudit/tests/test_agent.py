import unittest

from agent import audit


class TestSecretsManagerAccessPolicyWildcardAudit(unittest.TestCase):
    def test_flags_wildcard_write(self):
        findings = audit([{"name": "p1", "resource_pattern": "*", "grants_write": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_scoped_policy(self):
        findings = audit([{"name": "p1", "resource_pattern": "svc/db/*", "grants_write": True}])
        self.assertEqual(findings, [])

    def test_medium_for_wildcard_read(self):
        findings = audit([{"name": "p1", "resource_pattern": "*", "grants_write": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
