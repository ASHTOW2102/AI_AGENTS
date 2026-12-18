import unittest

from agent import audit


class TestStaleFeatureFlagDefaultMismatchAudit(unittest.TestCase):
    def test_flags_long_mismatch(self):
        findings = audit([{"name": "f1", "fallback_default": False, "current_served_value": True, "days_at_current_value": 90}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_matching(self):
        findings = audit([{"name": "f1", "fallback_default": True, "current_served_value": True, "days_at_current_value": 90}])
        self.assertEqual(findings, [])

    def test_medium_for_recent_mismatch(self):
        findings = audit([{"name": "f1", "fallback_default": False, "current_served_value": True, "days_at_current_value": 20}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
