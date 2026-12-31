import unittest

from agent import audit


class TestCustomerEmailUnsubscribeLinkBrokenForSegmentAudit(unittest.TestCase):
    def test_regulated_segment_many_recipients_is_high(self):
        findings = audit([{
            "template_name": "weekly-digest",
            "unsubscribe_link_broken_for_segment": "merged-legacy-accounts",
            "affected_recipient_count": 5000,
            "is_regulated_jurisdiction_segment": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_working(self):
        findings = audit([{
            "template_name": "weekly-digest",
            "unsubscribe_link_broken_for_segment": "",
            "affected_recipient_count": 5000,
            "is_regulated_jurisdiction_segment": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
