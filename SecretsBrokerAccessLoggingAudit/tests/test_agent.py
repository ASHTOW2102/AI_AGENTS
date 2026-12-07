import unittest
from agent import audit


class SecretsBrokerAccessLoggingAuditTests(unittest.TestCase):

    def test_disabled(self):
        self.assertTrue(audit({"access_audit_logging_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"access_audit_logging_enabled": True}))
