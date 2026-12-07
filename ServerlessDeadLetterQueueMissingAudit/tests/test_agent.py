import unittest
from agent import audit


class ServerlessDeadLetterQueueMissingAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"invocation_type": "async", "dead_letter_queue_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"invocation_type": "async", "dead_letter_queue_configured": True}))
