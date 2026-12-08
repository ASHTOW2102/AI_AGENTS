import unittest
from agent import audit


class CloudCostOrphanedVolumeAuditTests(unittest.TestCase):

    def test_orphaned(self):
        self.assertTrue(audit({"attached_instance_terminated": True, "was_deleted_on_termination": False}))

    def test_ok(self):
        self.assertFalse(audit({"attached_instance_terminated": True, "was_deleted_on_termination": True}))
