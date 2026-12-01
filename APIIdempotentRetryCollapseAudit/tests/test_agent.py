import unittest
from agent import audit


class APIIdempotentRetryCollapseAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"is_expensive_operation": True, "collapses_concurrent_identical_requests": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_expensive_operation": True, "collapses_concurrent_identical_requests": True}))
