import unittest
from agent import audit


class DatabaseConnectionHandleLeakAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"leaked_handle_count": 100, "max_acceptable_leaked_handles": 10}))

    def test_ok(self):
        self.assertFalse(audit({"leaked_handle_count": 5, "max_acceptable_leaked_handles": 10}))
