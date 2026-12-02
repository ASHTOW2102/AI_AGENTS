import unittest
from agent import audit


class FeatureFlagEnvironmentLeakAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"intended_for_environment": "development", "enabled_in_production": True}))

    def test_ok(self):
        self.assertFalse(audit({"intended_for_environment": "development", "enabled_in_production": False}))
