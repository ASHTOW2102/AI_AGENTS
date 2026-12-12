import unittest
from agent import audit


class LoadTestThrottleBypassAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"bypass_request_count": 100, "max_allowed_bypass_requests": 10}))

    def test_ok(self):
        self.assertFalse(audit({"bypass_request_count": 5, "max_allowed_bypass_requests": 10}))
