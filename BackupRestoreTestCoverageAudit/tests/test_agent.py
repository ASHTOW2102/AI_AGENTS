import unittest
from agent import audit


class BackupRestoreTestCoverageAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"days_since_last_restore_test": 100, "max_days_since_restore_test": 10}))

    def test_ok(self):
        self.assertFalse(audit({"days_since_last_restore_test": 5, "max_days_since_restore_test": 10}))
