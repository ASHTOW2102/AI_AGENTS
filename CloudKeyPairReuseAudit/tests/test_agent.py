import unittest
from agent import audit


class CloudKeyPairReuseAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"key_pair_shared_across_environments": True}))

    def test_ok(self):
        self.assertFalse(audit({"key_pair_shared_across_environments": False}))
