import unittest
from agent import audit


class SecretsScanningPreCommitAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_pre_commit_secret_scanning": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_pre_commit_secret_scanning": True}))
