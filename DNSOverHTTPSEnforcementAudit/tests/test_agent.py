import unittest
from agent import audit


class DNSOverHTTPSEnforcementAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"allows_arbitrary_doh_resolvers": True}))

    def test_ok(self):
        self.assertFalse(audit({"allows_arbitrary_doh_resolvers": False}))
