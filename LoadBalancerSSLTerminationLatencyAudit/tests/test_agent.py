import unittest
from agent import audit


class LoadBalancerSSLTerminationLatencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"tls_handshake_ms": 100, "max_handshake_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"tls_handshake_ms": 5, "max_handshake_ms": 10}))
