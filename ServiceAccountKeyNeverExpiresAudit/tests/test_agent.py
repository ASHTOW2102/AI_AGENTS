import unittest

from agent import audit


class TestServiceAccountKeyNeverExpiresAudit(unittest.TestCase):
    def test_flags_write_access_without_expiration(self):
        findings = audit([{"name": "s1", "has_expiration": False, "grants_write_access": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_expiration(self):
        findings = audit([{"name": "s1", "has_expiration": True, "grants_write_access": True}])
        self.assertEqual(findings, [])

    def test_medium_for_read_only_without_expiration(self):
        findings = audit([{"name": "s1", "has_expiration": False, "grants_write_access": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
