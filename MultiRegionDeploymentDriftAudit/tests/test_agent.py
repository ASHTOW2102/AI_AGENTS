import unittest

from agent import audit


class TestMultiRegionDeploymentDriftAudit(unittest.TestCase):
    def test_flags_long_standing_drift(self):
        findings = audit([
            {"name": "us-east", "version": "v2", "days_behind_majority": 0},
            {"name": "eu-west", "version": "v2", "days_behind_majority": 0},
            {"name": "ap-south", "version": "v1", "days_behind_majority": 30},
        ])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_aligned(self):
        findings = audit([
            {"name": "us-east", "version": "v2", "days_behind_majority": 0},
            {"name": "eu-west", "version": "v2", "days_behind_majority": 0},
        ])
        self.assertEqual(findings, [])

    def test_medium_for_recent_drift(self):
        findings = audit([
            {"name": "us-east", "version": "v2", "days_behind_majority": 0},
            {"name": "eu-west", "version": "v2", "days_behind_majority": 0},
            {"name": "ap-south", "version": "v1", "days_behind_majority": 2},
        ])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
