import unittest
from agent import audit


class SecretsRotationAuditTests(unittest.TestCase):

    def test_overdue(self):
        self.assertTrue(audit({"age_days": 400, "max_rotation_age_days": 90}))

    def test_ok(self):
        self.assertFalse(audit({"age_days": 30, "max_rotation_age_days": 90}))
