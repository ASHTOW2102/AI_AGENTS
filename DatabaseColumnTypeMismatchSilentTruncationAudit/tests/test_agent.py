import unittest

from agent import audit


class TestDatabaseColumnTypeMismatchSilentTruncationAudit(unittest.TestCase):
    def test_flags_silent_truncation(self):
        findings = audit([{"name": "bio", "app_max_length": 500, "db_max_length": 255, "db_truncates_silently": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_within_limit(self):
        findings = audit([{"name": "bio", "app_max_length": 200, "db_max_length": 255, "db_truncates_silently": True}])
        self.assertEqual(findings, [])

    def test_medium_for_strict_db_mismatch(self):
        findings = audit([{"name": "bio", "app_max_length": 500, "db_max_length": 255, "db_truncates_silently": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
