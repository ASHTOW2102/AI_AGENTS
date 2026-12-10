import unittest
from agent import audit


class GitBranchProtectionBypassAuditTests(unittest.TestCase):

    def test_force_push_allowed(self):
        self.assertTrue(audit({"allow_force_pushes": True}))

    def test_ok(self):
        self.assertFalse(audit({"allow_force_pushes": False, "required_reviews": 2, "admins_can_bypass": False}))
