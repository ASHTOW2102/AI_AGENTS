import unittest
from agent import audit


class GitLargeFileHistoryAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"largest_blob_size_mb": 200, "max_acceptable_blob_mb": 50, "uses_lfs": False}))

    def test_ok(self):
        self.assertFalse(audit({"largest_blob_size_mb": 200, "max_acceptable_blob_mb": 50, "uses_lfs": True}))
