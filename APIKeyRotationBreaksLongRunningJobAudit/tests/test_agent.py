import unittest

from agent import audit


class TestAPIKeyRotationBreaksLongRunningJobAudit(unittest.TestCase):
    def test_flags_runtime_exceeding_rotation(self):
        findings = audit([{"name": "j1", "caches_credentials_at_startup": True, "typical_runtime_hours": 10, "key_rotation_interval_hours": 8}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_not_caching(self):
        findings = audit([{"name": "j1", "caches_credentials_at_startup": False, "typical_runtime_hours": 10, "key_rotation_interval_hours": 8}])
        self.assertEqual(findings, [])

    def test_medium_for_close_to_rotation(self):
        findings = audit([{"name": "j1", "caches_credentials_at_startup": True, "typical_runtime_hours": 7, "key_rotation_interval_hours": 8}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_for_short_job(self):
        findings = audit([{"name": "j1", "caches_credentials_at_startup": True, "typical_runtime_hours": 1, "key_rotation_interval_hours": 8}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
