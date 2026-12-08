import unittest
from agent import audit


class DatabaseConnectionStringPlaintextLogAuditTests(unittest.TestCase):

    def test_leaked(self):
        self.assertTrue(audit({"logs_connection_string_on_error": True, "credentials_redacted_in_logs": False}))

    def test_ok(self):
        self.assertFalse(audit({"logs_connection_string_on_error": True, "credentials_redacted_in_logs": True}))
