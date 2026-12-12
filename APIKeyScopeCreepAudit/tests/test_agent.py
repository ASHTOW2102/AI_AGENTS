import unittest
from agent import audit


class APIKeyScopeCreepAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"scope_count": 100, "baseline_scope_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"scope_count": 5, "baseline_scope_count": 10}))
