import unittest

from agent import audit


class TestOnCallPagerFatigueAudit(unittest.TestCase):
    def test_flags_high_volume_low_actionability(self):
        findings = audit([{"name": "r1", "pages_last_week": 80, "actionable_page_ratio": 0.1}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_normal_volume(self):
        findings = audit([{"name": "r1", "pages_last_week": 10, "actionable_page_ratio": 0.9}])
        self.assertEqual(findings, [])

    def test_medium_for_high_volume_high_actionability(self):
        findings = audit([{"name": "r1", "pages_last_week": 60, "actionable_page_ratio": 0.8}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
