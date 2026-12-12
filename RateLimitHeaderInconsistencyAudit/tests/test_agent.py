import unittest
from agent import audit


class RateLimitHeaderInconsistencyAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"inconsistent_header_count": 100, "max_acceptable_inconsistencies": 10}))

    def test_ok(self):
        self.assertFalse(audit({"inconsistent_header_count": 5, "max_acceptable_inconsistencies": 10}))
