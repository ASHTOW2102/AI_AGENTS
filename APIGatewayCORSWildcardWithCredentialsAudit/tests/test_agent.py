import unittest

from agent import audit


class TestAPIGatewayCORSWildcardWithCredentialsAudit(unittest.TestCase):
    def test_flags_wildcard_with_credentials(self):
        findings = audit([{"name": "a1", "allowed_origin": "*", "allows_credentials": True, "reflects_origin_header": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_scoped_origin(self):
        findings = audit([{"name": "a1", "allowed_origin": "https://app.example.com", "allows_credentials": True, "reflects_origin_header": False}])
        self.assertEqual(findings, [])

    def test_medium_for_reflected_origin_with_credentials(self):
        findings = audit([{"name": "a1", "allowed_origin": "", "allows_credentials": True, "reflects_origin_header": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
