import unittest
from agent import audit


class RedisClusterSlotMigrationStallAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"pending_slot_migrations": 100, "max_pending_migrations": 10}))

    def test_ok(self):
        self.assertFalse(audit({"pending_slot_migrations": 5, "max_pending_migrations": 10}))
