import unittest

from agent import audit


class TestAPIIdempotencyKeyCollisionAcrossUsersAudit(unittest.TestCase):
    def test_global_scope_financial_cached_body_is_high(self):
        findings = audit([{
            "endpoint_name": "create-payout",
            "idempotency_key_scoped_per_account": False,
            "returns_cached_response_body": True,
            "is_financial_operation": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_scoped_per_account(self):
        findings = audit([{
            "endpoint_name": "create-payout",
            "idempotency_key_scoped_per_account": True,
            "returns_cached_response_body": True,
            "is_financial_operation": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
