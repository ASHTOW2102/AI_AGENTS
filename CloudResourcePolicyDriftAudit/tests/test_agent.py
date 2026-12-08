import unittest
from agent import audit


class CloudResourcePolicyDriftAuditTests(unittest.TestCase):

    def test_drifted(self):
        self.assertTrue(audit({"managed_by_iac": True, "live_config_differs_from_iac": True}))

    def test_ok(self):
        self.assertFalse(audit({"managed_by_iac": True, "live_config_differs_from_iac": False}))
