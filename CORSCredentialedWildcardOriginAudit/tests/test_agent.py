import unittest

from agent import audit


class TestCORSCredentialedWildcardOriginAudit(unittest.TestCase):
    def test_flags_wildcard_with_credentials(self):
        findings = audit([{"name": "c1", "allowed_origin": "*", "allows_credentials": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_specific_origin(self):
        findings = audit([{"name": "c1", "allowed_origin": "https://example.com", "allows_credentials": True}])
        self.assertEqual(findings, [])

    def test_medium_for_wildcard_without_credentials(self):
        findings = audit([{"name": "c1", "allowed_origin": "*", "allows_credentials": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
