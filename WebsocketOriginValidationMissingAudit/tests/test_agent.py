import unittest

from agent import audit


class TestWebsocketOriginValidationMissingAudit(unittest.TestCase):
    def test_flags_authenticated_endpoint_without_validation(self):
        findings = audit([{"name": "w1", "validates_origin": False, "requires_authentication": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_validation(self):
        findings = audit([{"name": "w1", "validates_origin": True, "requires_authentication": True}])
        self.assertEqual(findings, [])

    def test_medium_for_unauthenticated_endpoint(self):
        findings = audit([{"name": "w1", "validates_origin": False, "requires_authentication": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
