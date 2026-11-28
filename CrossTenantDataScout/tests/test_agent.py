import unittest
from agent import audit


class CrossTenantDataScoutTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_multi_tenant_table": True, "filters_by_tenant_id": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_multi_tenant_table": True, "filters_by_tenant_id": True}))
