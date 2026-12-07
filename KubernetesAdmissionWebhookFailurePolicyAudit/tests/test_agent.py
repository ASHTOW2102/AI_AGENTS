import unittest
from agent import audit


class KubernetesAdmissionWebhookFailurePolicyAuditTests(unittest.TestCase):

    def test_ignore(self):
        self.assertTrue(audit({"failure_policy": "Ignore"}))

    def test_ok(self):
        self.assertFalse(audit({"failure_policy": "Fail"}))
