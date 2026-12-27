import unittest

from agent import audit


class TestTLSCertificatePinningStaleBackupPinAudit(unittest.TestCase):
    def test_no_backup_pin_is_high(self):
        findings = audit([{
            "app_name": "mobile-ios",
            "primary_cert_days_until_rotation": 60,
            "backup_pin_days_until_expiry": 999,
            "has_backup_pin": False,
            "can_push_update_without_store_review": False,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_backup_outlasts_rotation(self):
        findings = audit([{
            "app_name": "mobile-ios",
            "primary_cert_days_until_rotation": 60,
            "backup_pin_days_until_expiry": 400,
            "has_backup_pin": True,
            "can_push_update_without_store_review": False,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
