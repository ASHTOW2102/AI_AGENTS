import unittest
from agent import audit


class APIWebhookSignatureReplayAuditTests(unittest.TestCase):

    def test_replayable(self):
        self.assertTrue(audit({"validates_signature": True, "validates_timestamp_or_nonce": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_signature": True, "validates_timestamp_or_nonce": True}))
