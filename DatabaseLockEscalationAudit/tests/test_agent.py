import unittest
from agent import audit


class DatabaseLockEscalationAuditTests(unittest.TestCase):

    def test_escalates(self):
        self.assertTrue(audit({"row_lock_count": 6000, "lock_escalation_threshold": 5000}))

    def test_ok(self):
        self.assertFalse(audit({"row_lock_count": 100, "lock_escalation_threshold": 5000}))
