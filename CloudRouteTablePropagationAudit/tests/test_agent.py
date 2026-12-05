import unittest
from agent import audit


class CloudRouteTablePropagationAuditTests(unittest.TestCase):

    def test_unallowlisted(self):
        self.assertTrue(audit({"propagation_enabled": True, "propagation_source_allowlisted": False}))

    def test_ok(self):
        self.assertFalse(audit({"propagation_enabled": True, "propagation_source_allowlisted": True}))
