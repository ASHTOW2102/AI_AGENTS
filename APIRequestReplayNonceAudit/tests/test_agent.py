import unittest
from agent import audit


class APIRequestReplayNonceAuditTests(unittest.TestCase):

    def test_replayable(self):
        self.assertTrue(audit({"requires_request_signing": True, "tracks_seen_nonces": False}))

    def test_ok(self):
        self.assertFalse(audit({"requires_request_signing": True, "tracks_seen_nonces": True}))
