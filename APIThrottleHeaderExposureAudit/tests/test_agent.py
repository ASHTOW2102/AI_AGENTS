import unittest
from agent import audit


class APIThrottleHeaderExposureAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"exposed_internal_headers": 100, "max_allowed_exposed_headers": 10}))

    def test_ok(self):
        self.assertFalse(audit({"exposed_internal_headers": 5, "max_allowed_exposed_headers": 10}))
