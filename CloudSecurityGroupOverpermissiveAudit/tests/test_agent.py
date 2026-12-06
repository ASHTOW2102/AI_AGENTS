import unittest
from agent import audit


class CloudSecurityGroupOverpermissiveAuditTests(unittest.TestCase):

    def test_open_ssh(self):
        self.assertTrue(audit({"cidr": "0.0.0.0/0", "port": 22}))

    def test_ok(self):
        self.assertFalse(audit({"cidr": "10.0.0.0/16", "port": 22}))
