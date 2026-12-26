import unittest

from agent import audit


class TestLoadBalancerStickySessionImbalanceAudit(unittest.TestCase):
    def test_flags_severe_imbalance(self):
        findings = audit([{"name": "b1", "session_share_pct": 60, "fleet_average_share_pct": 15, "uses_sticky_sessions": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_balanced(self):
        findings = audit([{"name": "b1", "session_share_pct": 16, "fleet_average_share_pct": 15, "uses_sticky_sessions": True}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_imbalance(self):
        findings = audit([{"name": "b1", "session_share_pct": 25, "fleet_average_share_pct": 15, "uses_sticky_sessions": True}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_without_sticky_sessions(self):
        findings = audit([{"name": "b1", "session_share_pct": 60, "fleet_average_share_pct": 15, "uses_sticky_sessions": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
