import unittest
from agent import audit


class APIConditionalRequestETagAuditTests(unittest.TestCase):

    def test_missing_validation(self):
        self.assertTrue(audit({"supports_conditional_update": True, "validates_if_match_etag": False}))

    def test_ok(self):
        self.assertFalse(audit({"supports_conditional_update": True, "validates_if_match_etag": True}))
