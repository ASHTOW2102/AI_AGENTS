import unittest
from agent import audit


class GitSubmoduleUntrustedURLAuditTests(unittest.TestCase):

    def test_insecure(self):
        self.assertTrue(audit({"url": "git://example.com/repo.git"}))

    def test_ok(self):
        self.assertFalse(audit({"url": "https://example.com/repo.git"}))
