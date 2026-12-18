import unittest

from agent import audit


class TestDuplicateNotificationSuppressionAudit(unittest.TestCase):
    def test_flags_high_duplicate_volume(self):
        findings = audit([{"name": "c1", "has_deduplication": False, "duplicate_sends_last_day": 40}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_deduplication(self):
        findings = audit([{"name": "c1", "has_deduplication": True, "duplicate_sends_last_day": 40}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_duplicates(self):
        findings = audit([{"name": "c1", "has_deduplication": False, "duplicate_sends_last_day": 8}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
