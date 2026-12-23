import unittest

from agent import audit


class TestEmailBounceRateSuppressionGapAudit(unittest.TestCase):
    def test_flags_high_bounce_rate(self):
        findings = audit([{"name": "c1", "hard_bounce_rate_pct": 8, "auto_suppresses_hard_bounces": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_suppression(self):
        findings = audit([{"name": "c1", "hard_bounce_rate_pct": 8, "auto_suppresses_hard_bounces": True}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_bounce_rate(self):
        findings = audit([{"name": "c1", "hard_bounce_rate_pct": 3, "auto_suppresses_hard_bounces": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
