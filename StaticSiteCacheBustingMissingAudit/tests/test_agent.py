import unittest

from agent import audit


class TestStaticSiteCacheBustingMissingAudit(unittest.TestCase):
    def test_flags_long_ttl_without_hash(self):
        findings = audit([{"path": "app.js", "has_content_hash_or_version": False, "cdn_cache_ttl_seconds": 604800}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_hash(self):
        findings = audit([{"path": "app.abc123.js", "has_content_hash_or_version": True, "cdn_cache_ttl_seconds": 604800}])
        self.assertEqual(findings, [])

    def test_medium_for_short_ttl_without_hash(self):
        findings = audit([{"path": "app.js", "has_content_hash_or_version": False, "cdn_cache_ttl_seconds": 60}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
