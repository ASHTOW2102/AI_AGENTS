import unittest

from agent import audit


class TestLogPIIRedactionGapAudit(unittest.TestCase):
    def test_flags_unredacted_ssn(self):
        findings = audit([{"log_name": "l1", "field_name": "user_ssn", "is_redacted": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_redacted(self):
        findings = audit([{"log_name": "l1", "field_name": "user_ssn", "is_redacted": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_critical_pii(self):
        findings = audit([{"log_name": "l1", "field_name": "user_email", "is_redacted": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
