import unittest
from agent import audit


class APIHeaderInjectionAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"reflects_user_input_in_response_headers": True, "sanitizes_header_values": False}))

    def test_ok(self):
        self.assertFalse(audit({"reflects_user_input_in_response_headers": True, "sanitizes_header_values": True}))
