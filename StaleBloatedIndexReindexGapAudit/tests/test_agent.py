import unittest

from agent import audit


class TestStaleBloatedIndexReindexGapAudit(unittest.TestCase):
    def test_flags_high_bloat(self):
        findings = audit([{"name": "i1", "bloat_ratio": 4.0, "has_reindex_schedule": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_schedule(self):
        findings = audit([{"name": "i1", "bloat_ratio": 4.0, "has_reindex_schedule": True}])
        self.assertEqual(findings, [])

    def test_medium_for_unused_bloated(self):
        findings = audit([{"name": "i1", "bloat_ratio": 2.0, "scans_last_30_days": 0, "has_reindex_schedule": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_still_scanned(self):
        findings = audit([{"name": "i1", "bloat_ratio": 2.0, "scans_last_30_days": 5, "has_reindex_schedule": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
