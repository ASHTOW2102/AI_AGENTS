import unittest

from agent import audit


class TestCustomerLoyaltyPointsExpiryNotCommunicatedAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "points_expire_on_fixed_schedule": True, "no_expiry_notice_sent": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "points_expire_on_fixed_schedule": False, "no_expiry_notice_sent": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "points_expire_on_fixed_schedule": True, "no_expiry_notice_sent": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
