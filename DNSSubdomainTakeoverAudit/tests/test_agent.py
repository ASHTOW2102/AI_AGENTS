import unittest
from agent import audit


class DNSSubdomainTakeoverAuditTests(unittest.TestCase):

    def test_dangling(self):
        self.assertTrue(audit({"record_type": "CNAME", "target_is_deprovisioned": True}))

    def test_ok(self):
        self.assertFalse(audit({"record_type": "CNAME", "target_is_deprovisioned": False}))
