import unittest
from agent import audit


class CloudIAMWildcardPermissionAuditTests(unittest.TestCase):

    def test_wildcard_action(self):
        self.assertTrue(audit({"effect": "Allow", "actions": ["*"], "resources": ["arn:aws:s3:::bucket"]}))

    def test_ok(self):
        self.assertFalse(audit({"effect": "Allow", "actions": ["s3:GetObject"], "resources": ["arn:aws:s3:::bucket/*"]}))
