import unittest
from agent import audit


class CloudLogRetentionGapAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"retention_days": 7, "min_required_days": 90}))

    def test_ok(self):
        self.assertFalse(audit({"retention_days": 120, "min_required_days": 90}))
