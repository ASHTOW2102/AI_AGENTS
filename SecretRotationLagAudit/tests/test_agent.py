import unittest
from agent import audit


class SecretRotationLagAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"days_since_last_rotation": 100, "max_rotation_interval_days": 10}))

    def test_ok(self):
        self.assertFalse(audit({"days_since_last_rotation": 5, "max_rotation_interval_days": 10}))
