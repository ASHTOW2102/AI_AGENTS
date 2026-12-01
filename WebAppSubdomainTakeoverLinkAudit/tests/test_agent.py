import unittest
from agent import audit


class WebAppSubdomainTakeoverLinkAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"contains_link_to_deprovisioned_subdomain": True}))

    def test_ok(self):
        self.assertFalse(audit({"contains_link_to_deprovisioned_subdomain": False}))
