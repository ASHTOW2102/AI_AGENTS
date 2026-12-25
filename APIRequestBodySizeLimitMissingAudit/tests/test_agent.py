import unittest

from agent import audit


class TestAPIRequestBodySizeLimitMissingAudit(unittest.TestCase):
    def test_flags_unauthenticated_unlimited_upload(self):
        findings = audit([{"path": "/upload", "has_body_size_limit": False, "accepts_file_upload": True, "is_authenticated": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_limit(self):
        findings = audit([{"path": "/upload", "has_body_size_limit": True, "accepts_file_upload": True, "is_authenticated": False}])
        self.assertEqual(findings, [])

    def test_medium_for_authenticated_unlimited_upload(self):
        findings = audit([{"path": "/upload", "has_body_size_limit": False, "accepts_file_upload": True, "is_authenticated": True}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
