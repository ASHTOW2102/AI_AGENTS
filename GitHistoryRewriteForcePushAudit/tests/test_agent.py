import unittest
from agent import audit


class GitHistoryRewriteForcePushAuditTests(unittest.TestCase):

    def test_allowed(self):
        self.assertTrue(audit({"force_push_allowed_on_default_branch": True}))

    def test_ok(self):
        self.assertFalse(audit({"force_push_allowed_on_default_branch": False}))
