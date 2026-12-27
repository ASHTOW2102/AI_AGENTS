import unittest

from agent import audit


class TestOnCallRotationTimezoneGapAudit(unittest.TestCase):
    def test_night_handoff_primary_no_secondary_is_high(self):
        findings = audit([{
            "rotation_name": "payments-oncall",
            "handoff_hour_utc": 2,
            "member_utc_offset_hours": 1,
            "is_primary_oncall_service": True,
            "has_secondary_coverage": False,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_daytime_handoff_no_finding(self):
        findings = audit([{
            "rotation_name": "internal-tools-oncall",
            "handoff_hour_utc": 14,
            "member_utc_offset_hours": -5,
            "is_primary_oncall_service": True,
            "has_secondary_coverage": False,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
