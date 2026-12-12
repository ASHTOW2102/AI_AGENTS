import unittest
from agent import audit


class ContainerRestartLoopAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"restart_count_last_hour": 100, "max_restarts_per_hour": 10}))

    def test_ok(self):
        self.assertFalse(audit({"restart_count_last_hour": 5, "max_restarts_per_hour": 10}))
