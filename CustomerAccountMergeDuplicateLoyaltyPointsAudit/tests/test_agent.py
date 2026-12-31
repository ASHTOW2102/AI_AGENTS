import unittest

from agent import audit


class TestCustomerAccountMergeDuplicateLoyaltyPointsAudit(unittest.TestCase):
    def test_cash_value_large_balance_shared_referral_is_high(self):
        findings = audit([{
            "merge_id": "merge-8821",
            "checks_prior_merge_history": False,
            "combined_loyalty_points": 25000,
            "source_accounts_share_referral_origin": True,
            "points_redeemable_for_cash_value": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_checked(self):
        findings = audit([{
            "merge_id": "merge-8821",
            "checks_prior_merge_history": True,
            "combined_loyalty_points": 25000,
            "source_accounts_share_referral_origin": True,
            "points_redeemable_for_cash_value": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
