import unittest
from agent import audit


class ServiceMeshRetryStormAuditTests(unittest.TestCase):

    def test_no_budget(self):
        self.assertTrue(audit({"max_retries": 3, "retry_budget_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"max_retries": 3, "retry_budget_enabled": True}))
