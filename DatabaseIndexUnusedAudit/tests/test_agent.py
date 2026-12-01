import unittest
from agent import audit


class DatabaseIndexUnusedAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"scan_count_last_30_days": 0}))

    def test_ok(self):
        self.assertFalse(audit({"scan_count_last_30_days": 150}))
