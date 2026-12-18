import unittest

from agent import audit


class TestOrphanedDNSRecordAudit(unittest.TestCase):
    def test_flags_third_party_takeover_risk(self):
        findings = audit([{"name": "r1", "target_is_active": False, "record_type": "CNAME", "target_is_third_party": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_active_target(self):
        findings = audit([{"name": "r1", "target_is_active": True, "record_type": "CNAME"}])
        self.assertEqual(findings, [])

    def test_medium_for_inactive_internal_target(self):
        findings = audit([{"name": "r1", "target_is_active": False, "record_type": "A", "target_is_third_party": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
