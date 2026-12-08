import unittest
from agent import audit


class LoadBalancerListenerCertificateChainAuditTests(unittest.TestCase):

    def test_missing_chain(self):
        self.assertTrue(audit({"intermediate_chain_attached": False}))

    def test_ok(self):
        self.assertFalse(audit({"intermediate_chain_attached": True}))
