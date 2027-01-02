import unittest

from agent import audit


class TestCustomerReviewModerationQueueStaleBacklogAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "backlog_older_than_sla": True, "reviews_publish_automatically_after_timeout": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "backlog_older_than_sla": False, "reviews_publish_automatically_after_timeout": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "backlog_older_than_sla": True, "reviews_publish_automatically_after_timeout": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
