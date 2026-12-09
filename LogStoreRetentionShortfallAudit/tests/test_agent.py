import unittest
from agent import audit


class LogStoreRetentionShortfallAuditTests(unittest.TestCase):

    def test_short_retention(self):
        self.assertTrue(audit({"retention_days": 30, "compliance_required_days": 365}))

    def test_ok(self):
        self.assertFalse(audit({"retention_days": 400, "compliance_required_days": 365, "immutable": True}))
