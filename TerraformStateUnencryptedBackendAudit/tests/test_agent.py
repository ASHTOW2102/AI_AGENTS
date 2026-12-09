import unittest
from agent import audit


class TerraformStateUnencryptedBackendAuditTests(unittest.TestCase):

    def test_unencrypted(self):
        self.assertTrue(audit({"encrypted": False}))

    def test_ok(self):
        self.assertFalse(audit({"encrypted": True, "type": "s3"}))
