import unittest

from agent import audit


class TestCustomerOnboardingChecklistStepSilentlySkippableAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "step_can_be_skipped_without_flag": True, "step_gates_compliance_requirement": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "step_can_be_skipped_without_flag": False, "step_gates_compliance_requirement": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "step_can_be_skipped_without_flag": True, "step_gates_compliance_requirement": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
