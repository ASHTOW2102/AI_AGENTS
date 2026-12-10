import unittest
from agent import audit


class SessionFixationTokenReuseAuditTests(unittest.TestCase):

    def test_no_rotation(self):
        self.assertTrue(audit({"rotates_session_on_login": False}))

    def test_ok(self):
        self.assertFalse(audit({"rotates_session_on_login": True, "rotates_session_on_privilege_change": True}))
