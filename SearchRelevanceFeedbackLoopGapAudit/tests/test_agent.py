import unittest

from agent import audit


class TestSearchRelevanceFeedbackLoopGapAudit(unittest.TestCase):
    def test_flags_high_zero_result_no_feedback(self):
        findings = audit([{"name": "i1", "uses_click_feedback": False, "zero_result_rate_pct": 20}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_feedback(self):
        findings = audit([{"name": "i1", "uses_click_feedback": True, "zero_result_rate_pct": 20}])
        self.assertEqual(findings, [])

    def test_medium_for_low_zero_result_no_feedback(self):
        findings = audit([{"name": "i1", "uses_click_feedback": False, "zero_result_rate_pct": 2}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
