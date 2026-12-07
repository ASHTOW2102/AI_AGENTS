import unittest
from agent import audit


class APIGRPCDeadlineMissingAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"deadline_set": False}))

    def test_ok(self):
        self.assertFalse(audit({"deadline_set": True}))
