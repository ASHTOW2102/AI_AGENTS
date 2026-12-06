import unittest
from agent import audit


class GitPreReceiveHookBypassAuditTests(unittest.TestCase):

    def test_bypassable(self):
        self.assertTrue(audit({"pre_receive_hooks_enabled": True, "admin_bypass_allowed": True}))

    def test_ok(self):
        self.assertFalse(audit({"pre_receive_hooks_enabled": True, "admin_bypass_allowed": False}))
