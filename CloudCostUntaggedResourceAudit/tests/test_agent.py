import unittest
from agent import audit


class CloudCostUntaggedResourceAuditTests(unittest.TestCase):

    def test_untagged(self):
        self.assertTrue(audit({"tags": {}}))

    def test_ok(self):
        self.assertFalse(audit({"tags": {"team": "platform"}}))
