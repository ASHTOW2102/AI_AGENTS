import unittest

from agent import audit


class TestStorageLifecycleTransitionCostAudit(unittest.TestCase):
    def test_flags_large_old_bucket(self):
        findings = audit([{"name": "b1", "has_lifecycle_rule": False, "avg_object_age_days": 400, "size_gb": 5000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_rule(self):
        findings = audit([{"name": "b1", "has_lifecycle_rule": True, "avg_object_age_days": 400, "size_gb": 5000}])
        self.assertEqual(findings, [])

    def test_medium_for_moderate_age(self):
        findings = audit([{"name": "b1", "has_lifecycle_rule": False, "avg_object_age_days": 200, "size_gb": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
