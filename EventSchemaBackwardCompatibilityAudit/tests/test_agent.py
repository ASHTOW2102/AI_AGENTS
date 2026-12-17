import unittest

from agent import audit


class TestEventSchemaBackwardCompatibilityAudit(unittest.TestCase):
    def test_flags_removal_with_many_consumers(self):
        findings = audit([{"event_name": "ev1", "change_type": "remove_field", "field_name": "f1", "active_consumer_count": 5}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_additive_change(self):
        findings = audit([{"event_name": "ev1", "change_type": "add_field", "field_name": "f1", "active_consumer_count": 5}])
        self.assertEqual(findings, [])

    def test_medium_for_single_consumer(self):
        findings = audit([{"event_name": "ev1", "change_type": "change_field_type", "field_name": "f1", "active_consumer_count": 1}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
