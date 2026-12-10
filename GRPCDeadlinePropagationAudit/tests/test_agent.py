import unittest
from agent import audit


class GRPCDeadlinePropagationAuditTests(unittest.TestCase):

    def test_no_propagation(self):
        self.assertTrue(audit({"propagates_deadline": False}))

    def test_ok(self):
        self.assertFalse(audit({"propagates_deadline": True, "has_default_deadline": True}))
