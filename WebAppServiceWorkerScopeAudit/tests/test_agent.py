import unittest
from agent import audit


class WebAppServiceWorkerScopeAuditTests(unittest.TestCase):

    def test_overbroad(self):
        self.assertTrue(audit({"scope": "/", "required_scope": "/app/"}))

    def test_ok(self):
        self.assertFalse(audit({"scope": "/app/", "required_scope": "/app/"}))
