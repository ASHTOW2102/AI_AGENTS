import unittest
from agent import audit


class DistributedLockHoldTimeAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"hold_time_ms": 100, "max_safe_hold_time_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"hold_time_ms": 5, "max_safe_hold_time_ms": 10}))
