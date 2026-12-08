import unittest
from agent import audit


class APIGraphQLAliasOverloadAuditTests(unittest.TestCase):

    def test_unbounded(self):
        self.assertTrue(audit({"allows_field_aliasing": True, "alias_count_limit": 0}))

    def test_ok(self):
        self.assertFalse(audit({"allows_field_aliasing": True, "alias_count_limit": 50}))
