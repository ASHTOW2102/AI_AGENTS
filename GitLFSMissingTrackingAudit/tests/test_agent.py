import unittest
from agent import audit


class GitLFSMissingTrackingAuditTests(unittest.TestCase):

    def test_untracked_large_file(self):
        self.assertTrue(audit({"files": [{"size_mb": 50, "lfs_tracked": False}]}))

    def test_ok(self):
        self.assertFalse(audit({"files": [{"size_mb": 50, "lfs_tracked": True}]}))
