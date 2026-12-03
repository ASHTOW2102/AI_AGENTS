import unittest
from agent import audit


class WebAppLogoutInvalidationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"invalidates_server_side_session_on_logout": False}))

    def test_ok(self):
        self.assertFalse(audit({"invalidates_server_side_session_on_logout": True}))
