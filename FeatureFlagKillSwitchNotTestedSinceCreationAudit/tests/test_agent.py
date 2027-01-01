import unittest

from agent import audit


class TestFeatureFlagKillSwitchNotTestedSinceCreationAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "kill_switch_never_tested": True, "guards_critical_path": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "kill_switch_never_tested": False, "guards_critical_path": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "kill_switch_never_tested": True, "guards_critical_path": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
