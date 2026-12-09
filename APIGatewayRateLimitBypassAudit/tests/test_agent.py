import unittest
from agent import audit


class APIGatewayRateLimitBypassAuditTests(unittest.TestCase):

    def test_spoofable_header(self):
        self.assertTrue(audit({"rate_limited": True, "trusts_client_ip_header": True}))

    def test_ok(self):
        self.assertFalse(audit({"rate_limited": True, "trusts_client_ip_header": False, "sensitive": True}))
