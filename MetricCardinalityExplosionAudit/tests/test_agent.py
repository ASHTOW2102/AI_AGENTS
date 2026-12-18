import unittest

from agent import audit


class TestMetricCardinalityExplosionAudit(unittest.TestCase):
    def test_flags_large_series_count(self):
        findings = audit([{"name": "m1", "labels": ["user_id"], "estimated_series_count": 500000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_safe_labels(self):
        findings = audit([{"name": "m1", "labels": ["region"], "estimated_series_count": 500000}])
        self.assertEqual(findings, [])

    def test_medium_for_small_series_count(self):
        findings = audit([{"name": "m1", "labels": ["request_id"], "estimated_series_count": 500}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
