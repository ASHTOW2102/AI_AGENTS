import unittest

from agent import audit


class TestSearchIndexFreshnessSLABreachAudit(unittest.TestCase):
    def test_flags_far_past_sla(self):
        findings = audit([{"name": "i1", "hours_since_reindex": 48, "freshness_sla_hours": 12}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_within_sla(self):
        findings = audit([{"name": "i1", "hours_since_reindex": 2, "freshness_sla_hours": 12}])
        self.assertEqual(findings, [])

    def test_medium_mildly_past_sla(self):
        findings = audit([{"name": "i1", "hours_since_reindex": 15, "freshness_sla_hours": 12}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
