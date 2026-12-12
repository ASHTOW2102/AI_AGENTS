import unittest
from agent import audit


class ProxyHeaderSpoofingAttemptAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"spoofed_header_attempts": 100, "max_acceptable_attempts": 10}))

    def test_ok(self):
        self.assertFalse(audit({"spoofed_header_attempts": 5, "max_acceptable_attempts": 10}))
