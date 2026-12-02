import unittest
from agent import audit


class ServerlessVPCConnectivityAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"needs_vpc_resource_access": True, "attached_to_vpc": False}))

    def test_ok(self):
        self.assertFalse(audit({"needs_vpc_resource_access": True, "attached_to_vpc": True}))
