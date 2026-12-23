import unittest

from agent import audit


class TestLogRetentionComplianceGapAudit(unittest.TestCase):
    def test_flags_audit_log_shortfall(self):
        findings = audit([{"name": "s1", "retention_days": 30, "required_days": 365, "is_audit_log": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_sufficient(self):
        findings = audit([{"name": "s1", "retention_days": 400, "required_days": 365, "is_audit_log": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_audit_shortfall(self):
        findings = audit([{"name": "s1", "retention_days": 10, "required_days": 30, "is_audit_log": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
