import unittest
from agent import audit


class APIClientCertificateRevocationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"checks_revocation_status": False}))

    def test_ok(self):
        self.assertFalse(audit({"checks_revocation_status": True}))
