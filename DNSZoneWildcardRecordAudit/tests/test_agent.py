import unittest
from agent import audit


class DNSZoneWildcardRecordAuditTests(unittest.TestCase):

    def test_wildcard(self):
        self.assertTrue(audit({"records": [{"name": "*.example.com"}]}))

    def test_ok(self):
        self.assertFalse(audit({"records": [{"name": "*.example.com"}], "wildcard_intentional": True}))
