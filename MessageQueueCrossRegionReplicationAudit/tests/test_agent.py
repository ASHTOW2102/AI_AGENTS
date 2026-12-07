import unittest
from agent import audit


class MessageQueueCrossRegionReplicationAuditTests(unittest.TestCase):

    def test_violation(self):
        self.assertTrue(audit({"subject_to_data_residency": True, "cross_region_replication_enabled": True}))

    def test_ok(self):
        self.assertFalse(audit({"subject_to_data_residency": True, "cross_region_replication_enabled": False}))
