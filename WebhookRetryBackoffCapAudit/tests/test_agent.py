import unittest
from agent import audit


class WebhookRetryBackoffCapAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"backoff_seconds": 100, "max_backoff_seconds": 10}))

    def test_ok(self):
        self.assertFalse(audit({"backoff_seconds": 5, "max_backoff_seconds": 10}))
