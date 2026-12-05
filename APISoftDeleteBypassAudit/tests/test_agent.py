import unittest
from agent import audit


class APISoftDeleteBypassAuditTests(unittest.TestCase):

    def test_bypass(self):
        self.assertTrue(audit({"uses_soft_delete": True, "allows_hard_delete_override": True}))

    def test_ok(self):
        self.assertFalse(audit({"uses_soft_delete": True, "allows_hard_delete_override": False}))
