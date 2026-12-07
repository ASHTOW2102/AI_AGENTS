import unittest
from agent import audit


class ContainerLivenessProbeMissingAuditTests(unittest.TestCase):

    def test_missing(self):
        self.assertTrue(audit({"liveness_probe_configured": False}))

    def test_ok(self):
        self.assertFalse(audit({"liveness_probe_configured": True}))
