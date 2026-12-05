import unittest
from agent import audit


class DatabaseDeadlockRateAuditTests(unittest.TestCase):

    def test_high_rate(self):
        self.assertTrue(audit({"deadlocks_per_hour": 20, "max_acceptable_deadlocks_per_hour": 5}))

    def test_ok(self):
        self.assertFalse(audit({"deadlocks_per_hour": 1, "max_acceptable_deadlocks_per_hour": 5}))
