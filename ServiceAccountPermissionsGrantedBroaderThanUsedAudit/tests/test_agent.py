import unittest

from agent import audit


class TestServiceAccountPermissionsGrantedBroaderThanUsedAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "granted_scope_broader_than_observed_usage": True, "never_reviewed_against_actual_calls": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "granted_scope_broader_than_observed_usage": False, "never_reviewed_against_actual_calls": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "granted_scope_broader_than_observed_usage": True, "never_reviewed_against_actual_calls": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
