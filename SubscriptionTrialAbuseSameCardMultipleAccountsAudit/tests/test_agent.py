import unittest

from agent import audit


class TestSubscriptionTrialAbuseSameCardMultipleAccountsAudit(unittest.TestCase):
    def test_shared_card_fast_window_is_high(self):
        findings = audit([{
            "cluster_id": "card-fp-9981",
            "distinct_account_count": 8,
            "shared_identifier_type": "payment_card",
            "signup_window_hours": 6,
            "all_accounts_still_in_trial": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_below_threshold(self):
        findings = audit([{
            "cluster_id": "card-fp-9981",
            "distinct_account_count": 2,
            "shared_identifier_type": "payment_card",
            "signup_window_hours": 6,
            "all_accounts_still_in_trial": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
