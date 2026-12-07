import unittest
from agent import audit


class DatabaseReplicationSlotLagAuditTests(unittest.TestCase):

    def test_excessive(self):
        self.assertTrue(audit({"retained_wal_mb": 50000, "max_retained_wal_mb": 10000}))

    def test_ok(self):
        self.assertFalse(audit({"retained_wal_mb": 100, "max_retained_wal_mb": 10000}))
