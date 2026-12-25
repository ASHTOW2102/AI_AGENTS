import unittest

from agent import audit


class TestCronJobTimezoneDaylightShiftAudit(unittest.TestCase):
    def test_flags_critical_dst_job(self):
        findings = audit([{"name": "j1", "uses_local_timezone": True, "observes_dst": True, "is_business_critical": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_utc_job(self):
        findings = audit([{"name": "j1", "uses_local_timezone": False, "observes_dst": True, "is_business_critical": True}])
        self.assertEqual(findings, [])

    def test_medium_for_noncritical_dst_job(self):
        findings = audit([{"name": "j1", "uses_local_timezone": True, "observes_dst": True, "is_business_critical": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_without_dst(self):
        findings = audit([{"name": "j1", "uses_local_timezone": True, "observes_dst": False, "is_business_critical": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
