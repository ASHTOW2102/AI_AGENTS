import unittest
from agent import audit


class KubernetesResourceQuotaBreachAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"quota_usage_pct": 100, "max_safe_quota_usage_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"quota_usage_pct": 5, "max_safe_quota_usage_pct": 10}))
