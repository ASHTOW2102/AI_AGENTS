import unittest
from agent import audit


class GitCommitEmailSpoofingAuditTests(unittest.TestCase):

    def test_spoofable(self):
        self.assertTrue(audit({"requires_signed_commits": False, "blocks_unverified_author_email": False}))

    def test_ok(self):
        self.assertFalse(audit({"requires_signed_commits": True, "blocks_unverified_author_email": False}))
