import unittest

from agent import audit


class TestServiceMeshRetryBudgetExhaustionAudit(unittest.TestCase):
    def test_high_amplification_critical_chain_is_high(self):
        findings = audit([{
            "service_name": "order-service",
            "max_retries_per_request": 3,
            "has_retry_budget_cap": False,
            "downstream_dependency_count": 2,
            "is_in_critical_call_chain": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_budget_cap(self):
        findings = audit([{
            "service_name": "order-service",
            "max_retries_per_request": 3,
            "has_retry_budget_cap": True,
            "downstream_dependency_count": 2,
            "is_in_critical_call_chain": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
