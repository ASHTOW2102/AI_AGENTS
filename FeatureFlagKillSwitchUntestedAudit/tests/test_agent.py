import unittest

from agent import audit


class TestFeatureFlagKillSwitchUntestedAudit(unittest.TestCase):
    def test_flags_critical_untested_switch(self):
        findings = audit([{"name": "k1", "is_kill_switch": True, "ever_toggled_off": False, "protects_critical_path": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_tested(self):
        findings = audit([{"name": "k1", "is_kill_switch": True, "ever_toggled_off": True, "protects_critical_path": True}])
        self.assertEqual(findings, [])

    def test_medium_for_noncritical_untested(self):
        findings = audit([{"name": "k1", "is_kill_switch": True, "ever_toggled_off": False, "protects_critical_path": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
