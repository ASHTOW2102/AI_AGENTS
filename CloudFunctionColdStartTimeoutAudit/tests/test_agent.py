import unittest
from agent import audit


class CloudFunctionColdStartTimeoutAuditTests(unittest.TestCase):

    def test_tight_timeout(self):
        self.assertTrue(audit({"timeout_seconds": 3, "observed_cold_start_seconds": 2.5}))

    def test_ok(self):
        self.assertFalse(audit({"timeout_seconds": 30, "observed_cold_start_seconds": 2}))
