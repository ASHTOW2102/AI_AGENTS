import unittest
from agent import audit


class LoadBalancerConnectionDrainAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"connection_draining_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"connection_draining_enabled": True}))
