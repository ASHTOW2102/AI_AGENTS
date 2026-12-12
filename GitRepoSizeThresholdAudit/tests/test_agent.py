import unittest
from agent import audit


class GitRepoSizeThresholdAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"repo_size_mb": 100, "max_recommended_repo_size_mb": 10}))

    def test_ok(self):
        self.assertFalse(audit({"repo_size_mb": 5, "max_recommended_repo_size_mb": 10}))
