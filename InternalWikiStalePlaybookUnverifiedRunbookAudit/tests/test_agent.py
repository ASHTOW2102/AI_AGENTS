import unittest

from agent import audit


class TestInternalWikiStalePlaybookUnverifiedRunbookAudit(unittest.TestCase):
    def test_critical_long_unverified_is_high(self):
        findings = audit([{
            "runbook_name": "database-failover-runbook",
            "verified_since_last_related_major_change": False,
            "covers_production_critical_service": True,
            "days_since_last_major_change": 120,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_verified(self):
        findings = audit([{
            "runbook_name": "database-failover-runbook",
            "verified_since_last_related_major_change": True,
            "covers_production_critical_service": True,
            "days_since_last_major_change": 120,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
