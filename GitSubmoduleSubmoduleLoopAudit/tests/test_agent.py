import unittest
from agent import audit


class GitSubmoduleSubmoduleLoopAuditTests(unittest.TestCase):

    def test_cycle(self):
        self.assertTrue(audit({"submodule_dependency_cycle_detected": True}))

    def test_ok(self):
        self.assertFalse(audit({"submodule_dependency_cycle_detected": False}))
