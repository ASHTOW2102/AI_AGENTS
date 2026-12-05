import unittest
from agent import audit


class LoadBalancerTLSVersionAuditTests(unittest.TestCase):

    def test_deprecated(self):
        self.assertTrue(audit({"min_tls_version": "TLSv1.0"}))

    def test_ok(self):
        self.assertFalse(audit({"min_tls_version": "TLSv1.2"}))
