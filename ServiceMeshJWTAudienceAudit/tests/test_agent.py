import unittest
from agent import audit


class ServiceMeshJWTAudienceAuditTests(unittest.TestCase):

    def test_triggered(self):
        self.assertTrue(audit({"validates_jwt_audience": False}))

    def test_ok(self):
        self.assertFalse(audit({"validates_jwt_audience": True}))
