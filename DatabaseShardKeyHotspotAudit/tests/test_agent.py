import unittest
from agent import audit


class DatabaseShardKeyHotspotAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"shard_key_cardinality": 3, "shard_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"shard_key_cardinality": 1000, "shard_count": 10}))
