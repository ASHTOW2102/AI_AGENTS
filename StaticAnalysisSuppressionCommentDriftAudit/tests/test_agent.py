import unittest

from agent import audit


class TestStaticAnalysisSuppressionCommentDriftAudit(unittest.TestCase):
    def test_flags_critical_no_justification(self):
        findings = audit([{"location": "f.py:10", "has_justification_comment": False, "rule_severity": "critical"}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_justification(self):
        findings = audit([{"location": "f.py:10", "has_justification_comment": True, "rule_severity": "critical"}])
        self.assertEqual(findings, [])

    def test_medium_for_old_unjustified_suppression(self):
        findings = audit([{"location": "f.py:10", "has_justification_comment": False, "age_days": 400, "rule_severity": "low"}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_recent_unjustified(self):
        findings = audit([{"location": "f.py:10", "has_justification_comment": False, "age_days": 10, "rule_severity": "low"}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
