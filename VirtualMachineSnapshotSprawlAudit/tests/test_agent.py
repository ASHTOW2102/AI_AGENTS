import unittest
from agent import audit


class VirtualMachineSnapshotSprawlAuditTests(unittest.TestCase):

    def test_sprawl(self):
        self.assertTrue(audit({"snapshot_count": 10}))

    def test_ok(self):
        self.assertFalse(audit({"snapshot_count": 2, "oldest_snapshot_age_days": 10}))
