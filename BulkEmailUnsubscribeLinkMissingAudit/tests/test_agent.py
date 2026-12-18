import unittest

from agent import audit


class TestBulkEmailUnsubscribeLinkMissingAudit(unittest.TestCase):
    def test_flags_large_recipient_list_without_link(self):
        findings = audit([{"name": "t1", "has_unsubscribe_link": False, "is_marketing_email": True, "recipient_count": 5000}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_link(self):
        findings = audit([{"name": "t1", "has_unsubscribe_link": True, "is_marketing_email": True, "recipient_count": 5000}])
        self.assertEqual(findings, [])

    def test_medium_for_small_recipient_list(self):
        findings = audit([{"name": "t1", "has_unsubscribe_link": False, "is_marketing_email": True, "recipient_count": 50}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
