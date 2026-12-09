import unittest
from agent import audit


class ElasticsearchShardAllocationAuditTests(unittest.TestCase):

    def test_overallocated(self):
        self.assertTrue(audit({"primary_shards": 50, "cluster_node_count": 3}))

    def test_ok(self):
        self.assertFalse(audit({"primary_shards": 5, "cluster_node_count": 3, "expected_growth": "low"}))
