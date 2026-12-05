import unittest
from agent import audit


class GitLFSOrphanedObjectAuditTests(unittest.TestCase):

    def test_orphaned(self):
        self.assertTrue(audit({"referencing_commit_count": 0}))

    def test_ok(self):
        self.assertFalse(audit({"referencing_commit_count": 2}))
