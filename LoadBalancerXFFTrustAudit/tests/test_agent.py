import unittest
from agent import audit


class LoadBalancerXFFTrustAuditTests(unittest.TestCase):

    def test_spoofable(self):
        self.assertTrue(audit({"trusts_xff_for_security_decisions": True, "load_balancer_strips_client_xff": False}))

    def test_ok(self):
        self.assertFalse(audit({"trusts_xff_for_security_decisions": True, "load_balancer_strips_client_xff": True}))
