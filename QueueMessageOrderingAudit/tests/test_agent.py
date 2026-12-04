import unittest
from agent import audit


class QueueMessageOrderingAuditTests(unittest.TestCase):

    def test_mismatch(self):
        self.assertTrue(audit({"requires_strict_ordering": True, "is_fifo": False}))

    def test_ok(self):
        self.assertFalse(audit({"requires_strict_ordering": True, "is_fifo": True}))
