import unittest
from agent import audit


class FeatureFlagCrossEnvironmentBleedAuditTests(unittest.TestCase):

    def test_unscoped(self):
        self.assertTrue(audit({"shared_across_environments": True, "environment_key_scoped": False}))

    def test_ok(self):
        self.assertFalse(audit({"shared_across_environments": True, "environment_key_scoped": True}))
