import unittest
from agent import audit


class DNSDNSSECValidationAuditTests(unittest.TestCase):

    def test_not_enforced(self):
        self.assertTrue(audit({"dnssec_signing_enabled": True, "dnssec_validation_enforced": False}))

    def test_ok(self):
        self.assertFalse(audit({"dnssec_signing_enabled": True, "dnssec_validation_enforced": True}))
