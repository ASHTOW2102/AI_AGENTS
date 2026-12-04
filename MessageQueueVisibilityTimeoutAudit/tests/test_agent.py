import unittest
from agent import audit


class MessageQueueVisibilityTimeoutAuditTests(unittest.TestCase):

    def test_too_short(self):
        self.assertTrue(audit({"visibility_timeout_seconds": 10, "typical_processing_seconds": 30}))

    def test_ok(self):
        self.assertFalse(audit({"visibility_timeout_seconds": 60, "typical_processing_seconds": 30}))
