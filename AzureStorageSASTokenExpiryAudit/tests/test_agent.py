import unittest
from agent import audit


class AzureStorageSASTokenExpiryAuditTests(unittest.TestCase):

    def test_no_expiry(self):
        self.assertTrue(audit({"validity_hours": None}))

    def test_ok(self):
        self.assertFalse(audit({"validity_hours": 2, "permissions_include_delete": False}))
