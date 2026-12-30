import unittest

from agent import audit


class TestScheduledJobSilentNoOpWhenInputMissingAudit(unittest.TestCase):
    def test_repeated_missing_input_with_consumers_is_high(self):
        findings = audit([{
            "job_name": "daily-inventory-sync",
            "exits_success_on_missing_input": True,
            "consecutive_missing_input_runs": 5,
            "downstream_consumer_count": 3,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_fails_loudly(self):
        findings = audit([{
            "job_name": "daily-inventory-sync",
            "exits_success_on_missing_input": False,
            "consecutive_missing_input_runs": 5,
            "downstream_consumer_count": 3,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
