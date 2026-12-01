import unittest
from agent import audit


class DatabaseConnectionStringRotationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"credentials_last_rotated_days_ago": 200, "max_rotation_interval_days": 90}))

    def test_ok(self):
        self.assertFalse(audit({"credentials_last_rotated_days_ago": 30, "max_rotation_interval_days": 90}))
