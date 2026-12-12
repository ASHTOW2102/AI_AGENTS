import unittest
from agent import audit


class IAMAccessKeyAgeAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"key_age_days": 100, "max_key_age_days": 10}))

    def test_ok(self):
        self.assertFalse(audit({"key_age_days": 5, "max_key_age_days": 10}))
