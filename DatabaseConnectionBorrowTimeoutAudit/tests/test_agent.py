import unittest
from agent import audit


class DatabaseConnectionBorrowTimeoutAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"borrow_wait_ms": 100, "max_acceptable_borrow_wait_ms": 10}))

    def test_ok(self):
        self.assertFalse(audit({"borrow_wait_ms": 5, "max_acceptable_borrow_wait_ms": 10}))
