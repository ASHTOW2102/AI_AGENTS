import unittest
from agent import audit


class ContainerSidecarResourceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"has_resource_requests_set": False}))

    def test_ok(self):
        self.assertFalse(audit({"has_resource_requests_set": True}))
