import unittest
from agent import audit


class DockerHealthcheckMissingIntervalAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"healthcheck_interval_s": 100, "max_healthcheck_interval_s": 10}))

    def test_ok(self):
        self.assertFalse(audit({"healthcheck_interval_s": 5, "max_healthcheck_interval_s": 10}))
