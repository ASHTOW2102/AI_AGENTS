import unittest
from agent import audit


class DatabaseIdleInTransactionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_idle_in_transaction_timeout": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_idle_in_transaction_timeout": True}))
