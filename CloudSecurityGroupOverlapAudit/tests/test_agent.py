import unittest
from agent import audit


class CloudSecurityGroupOverlapAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"open_to_0_0_0_0": True, "port": 22}))

    def test_ok(self):
        self.assertFalse(audit({"open_to_0_0_0_0": False, "port": 22}))
