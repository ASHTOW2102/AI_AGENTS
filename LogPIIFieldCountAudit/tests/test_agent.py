import unittest
from agent import audit


class LogPIIFieldCountAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"unredacted_pii_field_count": 100, "max_allowed_pii_fields": 10}))

    def test_ok(self):
        self.assertFalse(audit({"unredacted_pii_field_count": 5, "max_allowed_pii_fields": 10}))
