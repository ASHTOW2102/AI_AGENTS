import unittest
from agent import audit


class DatabaseReplicationTopologyAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"requires_high_availability": True, "replica_count": 0}))

    def test_ok(self):
        self.assertFalse(audit({"requires_high_availability": True, "replica_count": 2}))
