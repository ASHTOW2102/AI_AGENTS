import unittest
from agent import audit


class LoadBalancerRequestRoutingLoopAuditTests(unittest.TestCase):

    def test_loop(self):
        self.assertTrue(audit({"forward_target": "listener-a", "source_listener": "listener-a"}))

    def test_ok(self):
        self.assertFalse(audit({"forward_target": "listener-b", "source_listener": "listener-a"}))
