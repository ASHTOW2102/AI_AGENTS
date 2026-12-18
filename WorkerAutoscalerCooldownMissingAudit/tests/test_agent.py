import unittest

from agent import audit


class TestWorkerAutoscalerCooldownMissingAudit(unittest.TestCase):
    def test_flags_thrashing_without_cooldown(self):
        findings = audit([{"name": "a1", "has_scale_down_cooldown": False, "scaling_events_last_hour": 15}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_cooldown(self):
        findings = audit([{"name": "a1", "has_scale_down_cooldown": True, "scaling_events_last_hour": 15}])
        self.assertEqual(findings, [])

    def test_medium_for_low_event_count(self):
        findings = audit([{"name": "a1", "has_scale_down_cooldown": False, "scaling_events_last_hour": 2}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
