import unittest
from agent import audit


class DatabaseQueryPlanCacheAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"plan_cache_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"plan_cache_enabled": True, "parameter_sniffing_enabled": True}))
