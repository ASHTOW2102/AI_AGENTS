import unittest
from agent import audit


class IAMRoleTrustPolicyWildcardAuditTests(unittest.TestCase):

    def test_wildcard_principal(self):
        self.assertTrue(audit({"trusted_principals": ["*"]}))

    def test_ok(self):
        self.assertFalse(audit({"trusted_principals": ["arn:aws:iam::123456789012:root"], "external_id_required": True, "cross_account": True}))
