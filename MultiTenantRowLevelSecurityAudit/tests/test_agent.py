import unittest
from agent import audit


class MultiTenantRowLevelSecurityAuditTests(unittest.TestCase):

    def test_no_rls(self):
        self.assertTrue(audit({"name": "orders", "multi_tenant": True, "row_level_security_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"multi_tenant": True, "row_level_security_enabled": True, "policy_covers_all_operations": True}))
