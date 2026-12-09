import unittest
from agent import audit


class S3BucketPublicAclAuditTests(unittest.TestCase):

    def test_public_acl(self):
        self.assertTrue(audit({"acl": "public-read"}))

    def test_ok(self):
        self.assertFalse(audit({"acl": "private", "versioning_enabled": True, "contains_sensitive_data": True}))
