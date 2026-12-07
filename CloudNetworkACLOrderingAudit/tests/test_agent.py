import unittest
from agent import audit


class CloudNetworkACLOrderingAuditTests(unittest.TestCase):

    def test_unreachable_allow(self):
        self.assertTrue(audit({"broad_deny_rule_number": 50, "specific_allow_rule_number": 100}))

    def test_ok(self):
        self.assertFalse(audit({"broad_deny_rule_number": 200, "specific_allow_rule_number": 100}))
