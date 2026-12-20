import unittest

from agent import audit


class TestPushNotificationTokenStaleAudit(unittest.TestCase):
    def test_flags_repeatedly_failing_targeted_token(self):
        findings = audit([{"token_id": "tok1", "days_since_last_failure": 10, "consecutive_failures": 8, "is_still_targeted": True}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_not_targeted(self):
        findings = audit([{"token_id": "tok1", "days_since_last_failure": 10, "consecutive_failures": 8, "is_still_targeted": False}])
        self.assertEqual(findings, [])

    def test_no_finding_for_few_failures(self):
        findings = audit([{"token_id": "tok1", "days_since_last_failure": 10, "consecutive_failures": 1, "is_still_targeted": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
