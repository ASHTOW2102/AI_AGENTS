import unittest
from agent import audit


class CertificateAuthorityTrustChainLengthAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"chain_length": 100, "max_recommended_chain_length": 10}))

    def test_ok(self):
        self.assertFalse(audit({"chain_length": 5, "max_recommended_chain_length": 10}))
