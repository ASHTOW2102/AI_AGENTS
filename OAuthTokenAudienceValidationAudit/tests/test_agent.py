import unittest
from agent import audit


class OAuthTokenAudienceValidationAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"validates_audience_claim": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_audience_claim": True}))
