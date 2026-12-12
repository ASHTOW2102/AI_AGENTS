import unittest
from agent import audit


class EnvoyRetryBudgetExhaustionAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"retry_budget_used_pct": 100, "max_retry_budget_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"retry_budget_used_pct": 5, "max_retry_budget_pct": 10}))
