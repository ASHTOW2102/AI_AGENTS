import unittest
from agent import audit


class DNSSECValidationAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"validates_dnssec": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_dnssec": True}))
