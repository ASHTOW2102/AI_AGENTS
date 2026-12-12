import unittest
from agent import audit


class TerraformDriftDetectionAuditTests(unittest.TestCase):

    def test_exceeds(self):
        self.assertTrue(audit({"drifted_resource_count": 100, "max_acceptable_drifted_resources": 10}))

    def test_ok(self):
        self.assertFalse(audit({"drifted_resource_count": 5, "max_acceptable_drifted_resources": 10}))
