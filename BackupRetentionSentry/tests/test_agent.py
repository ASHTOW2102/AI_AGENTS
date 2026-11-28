import unittest
from agent import audit


class BackupRetentionSentryTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"retention_days": 2000, "legal_max_retention_days": 365}))

    def test_ok(self):
        self.assertFalse(audit({"retention_days": 90, "legal_max_retention_days": 365}))
