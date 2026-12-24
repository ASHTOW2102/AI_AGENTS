import unittest

from agent import audit


class TestIncidentPostmortemActionItemStalenessAudit(unittest.TestCase):
    def test_flags_stale_recurrence_preventer(self):
        findings = audit([{"name": "ai1", "days_open": 120, "is_closed": False, "prevents_recurrence": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_closed(self):
        findings = audit([{"name": "ai1", "days_open": 120, "is_closed": True, "prevents_recurrence": True}])
        self.assertEqual(findings, [])

    def test_medium_for_stale_non_preventer(self):
        findings = audit([{"name": "ai1", "days_open": 120, "is_closed": False, "prevents_recurrence": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_when_recent(self):
        findings = audit([{"name": "ai1", "days_open": 10, "is_closed": False, "prevents_recurrence": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
