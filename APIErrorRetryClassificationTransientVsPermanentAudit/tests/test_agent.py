import unittest

from agent import audit


class TestAPIErrorRetryClassificationTransientVsPermanentAudit(unittest.TestCase):
    def test_high_waste_percent_is_high(self):
        findings = audit([{
            "client_name": "billing-sync-worker",
            "distinguishes_transient_from_permanent_errors": False,
            "retries_on_4xx_responses": True,
            "retry_attempts_wasted_on_permanent_errors_percent": 35.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_distinguished(self):
        findings = audit([{
            "client_name": "billing-sync-worker",
            "distinguishes_transient_from_permanent_errors": True,
            "retries_on_4xx_responses": True,
            "retry_attempts_wasted_on_permanent_errors_percent": 35.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
