import unittest
from agent import audit


class WebhookHmacVerificationGapAuditTests(unittest.TestCase):

    def test_no_verification(self):
        self.assertTrue(audit({"verifies_signature": False}))

    def test_ok(self):
        self.assertFalse(audit({"verifies_signature": True, "constant_time_compare": True}))
