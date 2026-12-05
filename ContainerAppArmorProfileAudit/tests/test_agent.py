import unittest
from agent import audit


class ContainerAppArmorProfileAuditTests(unittest.TestCase):

    def test_unconfined(self):
        self.assertTrue(audit({"apparmor_profile": "unconfined"}))

    def test_ok(self):
        self.assertFalse(audit({"apparmor_profile": "docker-default"}))
