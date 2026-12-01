import unittest
from agent import audit


class GitSubmoduleIntegrityAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_submodules": True, "pins_submodules_to_commit_sha": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_submodules": True, "pins_submodules_to_commit_sha": True}))
