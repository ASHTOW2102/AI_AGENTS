import unittest
from agent import audit


class GitSubmoduleStalePinAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"commits_behind": 100, "max_commits_behind": 10}))

    def test_ok(self):
        self.assertFalse(audit({"commits_behind": 5, "max_commits_behind": 10}))
