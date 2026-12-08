import unittest
from agent import audit


class GitWorktreeStaleLockAuditTests(unittest.TestCase):

    def test_stale(self):
        self.assertTrue(audit({"index_lock_present": True, "index_lock_age_seconds": 3600, "stale_lock_threshold_seconds": 600}))

    def test_ok(self):
        self.assertFalse(audit({"index_lock_present": True, "index_lock_age_seconds": 5, "stale_lock_threshold_seconds": 600}))
