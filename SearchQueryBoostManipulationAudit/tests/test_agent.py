import unittest
from agent import audit


class SearchQueryBoostManipulationAuditTests(unittest.TestCase):

    def test_unrestricted(self):
        self.assertTrue(audit({"accepts_user_supplied_boost": True, "boost_field_allowlisted": False}))

    def test_ok(self):
        self.assertFalse(audit({"accepts_user_supplied_boost": True, "boost_field_allowlisted": True}))
