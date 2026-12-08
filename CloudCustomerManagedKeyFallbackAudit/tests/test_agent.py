import unittest
from agent import audit


class CloudCustomerManagedKeyFallbackAuditTests(unittest.TestCase):

    def test_silent_fallback(self):
        self.assertTrue(audit({"requires_customer_managed_key": True, "falls_back_to_provider_key_on_failure": True}))

    def test_ok(self):
        self.assertFalse(audit({"requires_customer_managed_key": True, "falls_back_to_provider_key_on_failure": False}))
