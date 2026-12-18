import unittest

from agent import audit


class TestTimezoneAmbiguousSchedulingAudit(unittest.TestCase):
    def test_flags_dst_region_naive_time(self):
        findings = audit([{"name": "t1", "stores_timezone": False, "observes_daylight_saving": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_timezone(self):
        findings = audit([{"name": "t1", "stores_timezone": True, "observes_daylight_saving": True}])
        self.assertEqual(findings, [])

    def test_medium_for_non_dst_naive_time(self):
        findings = audit([{"name": "t1", "stores_timezone": False, "observes_daylight_saving": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
