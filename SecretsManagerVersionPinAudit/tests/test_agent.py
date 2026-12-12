import unittest
from agent import audit


class SecretsManagerVersionPinAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"versions_behind_latest": 100, "max_versions_behind": 10}))

    def test_ok(self):
        self.assertFalse(audit({"versions_behind_latest": 5, "max_versions_behind": 10}))
