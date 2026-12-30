import unittest

from agent import audit


class TestFeatureFlagDependentFlagOrderingAssumptionAudit(unittest.TestCase):
    def test_disabled_prerequisite_critical_path_is_high(self):
        findings = audit([{
            "flag_name": "new-checkout-step-2",
            "has_prerequisite_flag": True,
            "checks_prerequisite_at_runtime": False,
            "prerequisite_disabled_in_some_environment": True,
            "affects_critical_path": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_checked_at_runtime(self):
        findings = audit([{
            "flag_name": "new-checkout-step-2",
            "has_prerequisite_flag": True,
            "checks_prerequisite_at_runtime": True,
            "prerequisite_disabled_in_some_environment": True,
            "affects_critical_path": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
