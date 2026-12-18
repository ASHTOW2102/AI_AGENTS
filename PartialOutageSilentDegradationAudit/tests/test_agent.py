import unittest

from agent import audit


class TestPartialOutageSilentDegradationAudit(unittest.TestCase):
    def test_flags_stale_fallback_without_alert(self):
        findings = audit([{"name": "s1", "falls_back_on_dependency_failure": True, "raises_alert_on_fallback": False, "fallback_uses_stale_data": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_alert(self):
        findings = audit([{"name": "s1", "falls_back_on_dependency_failure": True, "raises_alert_on_fallback": True, "fallback_uses_stale_data": True}])
        self.assertEqual(findings, [])

    def test_medium_for_fresh_fallback_without_alert(self):
        findings = audit([{"name": "s1", "falls_back_on_dependency_failure": True, "raises_alert_on_fallback": False, "fallback_uses_stale_data": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
