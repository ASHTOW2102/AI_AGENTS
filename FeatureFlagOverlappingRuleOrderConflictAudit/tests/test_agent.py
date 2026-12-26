import unittest

from agent import audit


class TestFeatureFlagOverlappingRuleOrderConflictAudit(unittest.TestCase):
    def test_flags_billing_conflict(self):
        findings = audit([{"name": "f1", "has_overlapping_rules": True, "overlapping_rules_return_different_values": True, "affects_billing_logic": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_consistent(self):
        findings = audit([{"name": "f1", "has_overlapping_rules": True, "overlapping_rules_return_different_values": False, "affects_billing_logic": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonbilling_conflict(self):
        findings = audit([{"name": "f1", "has_overlapping_rules": True, "overlapping_rules_return_different_values": True, "affects_billing_logic": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
