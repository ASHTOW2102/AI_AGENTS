import unittest

from agent import audit


class TestThirdPartyAPIDeprecationUnmonitoredAudit(unittest.TestCase):
    def test_flags_imminent_untracked_sunset(self):
        findings = audit([{"name": "i1", "deprecation_announced": True, "days_until_sunset": 30, "tracked_in_backlog": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_tracked(self):
        findings = audit([{"name": "i1", "deprecation_announced": True, "days_until_sunset": 30, "tracked_in_backlog": True}])
        self.assertEqual(findings, [])

    def test_medium_for_distant_untracked_sunset(self):
        findings = audit([{"name": "i1", "deprecation_announced": True, "days_until_sunset": 300, "tracked_in_backlog": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
