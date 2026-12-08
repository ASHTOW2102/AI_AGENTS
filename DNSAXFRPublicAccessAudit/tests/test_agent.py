import unittest
from agent import audit


class DNSAXFRPublicAccessAuditTests(unittest.TestCase):

    def test_open(self):
        self.assertTrue(audit({"allows_axfr_from_any_client": True}))

    def test_ok(self):
        self.assertFalse(audit({"allows_axfr_from_any_client": False}))
