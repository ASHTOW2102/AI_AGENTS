import unittest
from agent import audit


class SQSVisibilityTimeoutMismatchAuditTests(unittest.TestCase):

    def test_mismatch(self):
        self.assertTrue(audit({"visibility_timeout_seconds": 30, "expected_processing_seconds": 60}))

    def test_ok(self):
        self.assertFalse(audit({"visibility_timeout_seconds": 120, "expected_processing_seconds": 60}))
