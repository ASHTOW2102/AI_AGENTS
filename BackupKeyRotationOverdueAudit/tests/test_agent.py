import unittest
from agent import audit


class BackupKeyRotationOverdueAuditTests(unittest.TestCase):

    def test_overdue_rotation(self):
        self.assertTrue(audit({"days_since_key_rotation": 400, "max_rotation_days": 90}))

    def test_ok(self):
        self.assertFalse(audit({"days_since_key_rotation": 10, "max_rotation_days": 90, "key_rotation_automated": True}))
