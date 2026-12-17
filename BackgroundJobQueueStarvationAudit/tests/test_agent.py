import unittest

from agent import audit


class TestBackgroundJobQueueStarvationAudit(unittest.TestCase):
    def test_flags_long_starved_queue(self):
        findings = audit([{"name": "q1", "oldest_unprocessed_minutes": 180, "has_reserved_capacity": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_reserved_capacity(self):
        findings = audit([{"name": "q1", "oldest_unprocessed_minutes": 180, "has_reserved_capacity": True}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_wait(self):
        findings = audit([{"name": "q1", "oldest_unprocessed_minutes": 45, "has_reserved_capacity": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
