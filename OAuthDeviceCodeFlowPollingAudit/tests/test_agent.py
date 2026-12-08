import unittest
from agent import audit


class OAuthDeviceCodeFlowPollingAuditTests(unittest.TestCase):

    def test_unenforced(self):
        self.assertTrue(audit({"enforces_polling_interval": False}))

    def test_ok(self):
        self.assertFalse(audit({"enforces_polling_interval": True}))
