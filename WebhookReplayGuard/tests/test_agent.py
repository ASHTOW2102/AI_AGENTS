import unittest
from agent import audit


class WebhookReplayGuardTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"signs_payload": True, "includes_timestamp_in_signature": False}))

    def test_ok(self):
        self.assertFalse(audit({"signs_payload": True, "includes_timestamp_in_signature": True}))
