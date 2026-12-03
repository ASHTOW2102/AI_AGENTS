import unittest
from agent import audit


class ServerlessProvisionedConcurrencyAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_latency_sensitive": True, "provisioned_concurrency_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_latency_sensitive": True, "provisioned_concurrency_configured": True}))
