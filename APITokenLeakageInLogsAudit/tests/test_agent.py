import unittest
from agent import audit


class APITokenLeakageInLogsAuditTests(unittest.TestCase):

    def test_unredacted(self):
        self.assertTrue(audit({"logs_request_headers": True, "auth_headers_redacted": False}))

    def test_ok(self):
        self.assertFalse(audit({"logs_request_headers": True, "auth_headers_redacted": True}))
