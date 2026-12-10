import unittest
from agent import audit


class PostgresLongRunningTransactionAuditTests(unittest.TestCase):

    def test_long_running(self):
        self.assertTrue(audit({"duration_seconds": 600, "max_duration_seconds": 300}))

    def test_ok(self):
        self.assertFalse(audit({"duration_seconds": 5, "max_duration_seconds": 300}))
