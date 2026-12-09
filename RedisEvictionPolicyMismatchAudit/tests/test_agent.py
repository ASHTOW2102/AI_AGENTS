import unittest
from agent import audit


class RedisEvictionPolicyMismatchAuditTests(unittest.TestCase):

    def test_cache_noeviction(self):
        self.assertTrue(audit({"maxmemory_policy": "noeviction", "workload_type": "cache"}))

    def test_ok(self):
        self.assertFalse(audit({"maxmemory_policy": "allkeys-lru", "workload_type": "cache"}))
