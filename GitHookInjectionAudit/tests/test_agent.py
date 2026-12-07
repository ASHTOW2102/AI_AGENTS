import unittest
from agent import audit


class GitHookInjectionAuditTests(unittest.TestCase):

    def test_unreviewed(self):
        self.assertTrue(audit({"auto_installs_hooks_from_tracked_directory": True, "hook_install_requires_review": False}))

    def test_ok(self):
        self.assertFalse(audit({"auto_installs_hooks_from_tracked_directory": True, "hook_install_requires_review": True}))
