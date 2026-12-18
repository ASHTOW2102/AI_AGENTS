import unittest

from agent import audit


class TestBulkDeleteConfirmationGapAudit(unittest.TestCase):
    def test_flags_high_volume_unconfirmed_delete(self):
        findings = audit([{"name": "op1", "requires_confirmation": False, "supports_dry_run": False, "max_affected_records": 5000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_confirmation(self):
        findings = audit([{"name": "op1", "requires_confirmation": True, "max_affected_records": 5000}])
        self.assertEqual(findings, [])

    def test_medium_for_low_volume_unconfirmed(self):
        findings = audit([{"name": "op1", "requires_confirmation": False, "supports_dry_run": False, "max_affected_records": 10}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
