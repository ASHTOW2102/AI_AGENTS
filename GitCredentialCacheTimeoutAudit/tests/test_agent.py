import unittest
from agent import audit


class GitCredentialCacheTimeoutAuditTests(unittest.TestCase):

    def test_too_long(self):
        self.assertTrue(audit({"timeout_seconds": 86400, "max_recommended_seconds": 3600}))

    def test_ok(self):
        self.assertFalse(audit({"timeout_seconds": 900, "max_recommended_seconds": 3600}))
