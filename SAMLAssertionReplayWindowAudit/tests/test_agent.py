import unittest

from agent import audit


class TestSAMLAssertionReplayWindowAudit(unittest.TestCase):
    def test_no_tracking_in_production_is_high(self):
        findings = audit([{
            "integration_name": "okta-sso",
            "tracks_assertion_ids": False,
            "replay_window_seconds": 60,
            "is_production": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_tracked_and_tight_window(self):
        findings = audit([{
            "integration_name": "okta-sso",
            "tracks_assertion_ids": True,
            "replay_window_seconds": 90,
            "is_production": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
