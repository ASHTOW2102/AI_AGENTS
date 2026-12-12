import unittest
from agent import audit


class LoadShedderThresholdBreachAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"shed_request_pct": 100, "max_acceptable_shed_pct": 10}))

    def test_ok(self):
        self.assertFalse(audit({"shed_request_pct": 5, "max_acceptable_shed_pct": 10}))
