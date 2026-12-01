import unittest
from agent import audit


class CloudResourceTagComplianceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"required_tags": ["owner", "env"], "present_tags": ["env"]}))

    def test_ok(self):
        self.assertFalse(audit({"required_tags": ["owner", "env"], "present_tags": ["owner", "env"]}))
