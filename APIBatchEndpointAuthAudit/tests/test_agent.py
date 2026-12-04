import unittest
from agent import audit


class APIBatchEndpointAuthAuditTests(unittest.TestCase):

    def test_missing_check(self):
        self.assertTrue(audit({"is_batch_endpoint": True, "per_item_authorization_enforced": False}))

    def test_ok(self):
        self.assertFalse(audit({"is_batch_endpoint": True, "per_item_authorization_enforced": True}))
