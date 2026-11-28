import unittest
from agent import audit


class PasswordResetTokenWatchTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"token_has_expiry": False}))

    def test_ok(self):
        self.assertFalse(audit({"token_has_expiry": True, "token_expires_minutes": 15, "max_allowed_minutes": 30}))
