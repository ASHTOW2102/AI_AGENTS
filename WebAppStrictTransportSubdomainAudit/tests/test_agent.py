import unittest
from agent import audit


class WebAppStrictTransportSubdomainAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"headers": {"strict-transport-security": "max-age=31536000"}}))

    def test_ok(self):
        self.assertFalse(audit({"headers": {"strict-transport-security": "max-age=31536000; includeSubDomains"}}))
