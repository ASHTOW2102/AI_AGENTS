import unittest
from agent import audit


class ServerlessVPCConfigLatencyAuditTests(unittest.TestCase):

    def test_no_warm_pool(self):
        self.assertTrue(audit({"vpc_attached": True, "warm_eni_pool_enabled": False}))

    def test_ok(self):
        self.assertFalse(audit({"vpc_attached": True, "warm_eni_pool_enabled": True}))
