import unittest
from agent import audit


class WebAppLocalStorageTokenAuditTests(unittest.TestCase):

    def test_stored(self):
        self.assertTrue(audit({"stores_auth_token_in_web_storage": True}))

    def test_ok(self):
        self.assertFalse(audit({"stores_auth_token_in_web_storage": False}))
