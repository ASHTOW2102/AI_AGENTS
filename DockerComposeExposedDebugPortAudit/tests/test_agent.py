import unittest
from agent import audit


class DockerComposeExposedDebugPortAuditTests(unittest.TestCase):

    def test_exposed_debug_port(self):
        self.assertTrue(audit({"exposed_ports": [5678], "environment": "production"}))

    def test_ok(self):
        self.assertFalse(audit({"exposed_ports": [5678], "environment": "development"}))
