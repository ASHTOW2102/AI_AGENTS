import unittest

from agent import audit


class TestAPIThrottlingAppliesPerInstanceNotGloballyAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "limit_enforced_per_instance": True, "traffic_balanced_across_many_instances": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "limit_enforced_per_instance": False, "traffic_balanced_across_many_instances": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "limit_enforced_per_instance": True, "traffic_balanced_across_many_instances": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
