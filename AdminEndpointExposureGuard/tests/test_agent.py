import unittest
from agent import audit


class AdminEndpointExposureGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"reachable_from_public_internet": True, "network_restriction_enforced": False}))

    def test_ok(self):
        self.assertFalse(audit({"reachable_from_public_internet": True, "network_restriction_enforced": True}))
