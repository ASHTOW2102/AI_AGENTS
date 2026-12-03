import unittest
from agent import audit


class WebAppClientSideRoutingAuthAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"enforces_route_auth_client_side_only": True, "enforces_auth_on_api_calls": False}))

    def test_ok(self):
        self.assertFalse(audit({"enforces_route_auth_client_side_only": True, "enforces_auth_on_api_calls": True}))
