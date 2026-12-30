import unittest

from agent import audit


class TestCustomerRefundApprovalThresholdBypassViaSplitAudit(unittest.TestCase):
    def test_same_agent_split_refunds_is_high(self):
        findings = audit([{
            "customer_id": "cust-7712",
            "split_transaction_count_same_day": 3,
            "combined_amount": 450.0,
            "manager_approval_threshold": 200.0,
            "each_transaction_under_threshold": True,
            "same_agent_processed_all": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_single_transaction(self):
        findings = audit([{
            "customer_id": "cust-7712",
            "split_transaction_count_same_day": 1,
            "combined_amount": 450.0,
            "manager_approval_threshold": 200.0,
            "each_transaction_under_threshold": True,
            "same_agent_processed_all": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
