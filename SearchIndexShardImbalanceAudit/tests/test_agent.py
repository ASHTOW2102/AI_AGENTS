import unittest
from agent import audit


class SearchIndexShardImbalanceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"shard_sizes_bytes": [100, 500]}))

    def test_ok(self):
        self.assertFalse(audit({"shard_sizes_bytes": [100, 150]}))
