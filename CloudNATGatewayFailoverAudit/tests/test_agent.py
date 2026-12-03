import unittest
from agent import audit


class CloudNATGatewayFailoverAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"spans_single_az": True, "has_redundant_nat_gateway": False}))

    def test_ok(self):
        self.assertFalse(audit({"spans_single_az": True, "has_redundant_nat_gateway": True}))
