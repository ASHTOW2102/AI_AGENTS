import unittest
from agent import audit


class SearchIndexMappingExplosionAuditTests(unittest.TestCase):

    def test_unbounded(self):
        self.assertTrue(audit({"dynamic_mapping_enabled": True, "total_fields_limit": 0}))

    def test_ok(self):
        self.assertFalse(audit({"dynamic_mapping_enabled": True, "total_fields_limit": 1000}))
