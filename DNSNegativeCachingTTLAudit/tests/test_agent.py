import unittest
from agent import audit


class DNSNegativeCachingTTLAuditTests(unittest.TestCase):

    def test_too_high(self):
        self.assertTrue(audit({"soa_negative_caching_ttl": 86400, "max_recommended_negative_ttl": 3600}))

    def test_ok(self):
        self.assertFalse(audit({"soa_negative_caching_ttl": 1800, "max_recommended_negative_ttl": 3600}))
