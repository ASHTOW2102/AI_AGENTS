import unittest

from agent import audit


class TestServerSideRequestForgeryTargetAudit(unittest.TestCase):
    def test_flags_redirect_following_fetcher(self):
        findings = audit([{"name": "f1", "blocks_internal_ranges": False, "resolves_user_supplied_url": True, "follows_redirects": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_blocked(self):
        findings = audit([{"name": "f1", "blocks_internal_ranges": True, "resolves_user_supplied_url": True}])
        self.assertEqual(findings, [])

    def test_medium_without_redirect_following(self):
        findings = audit([{"name": "f1", "blocks_internal_ranges": False, "resolves_user_supplied_url": True, "follows_redirects": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
