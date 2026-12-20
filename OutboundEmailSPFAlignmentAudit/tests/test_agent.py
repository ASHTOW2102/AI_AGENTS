import unittest

from agent import audit


class TestOutboundEmailSPFAlignmentAudit(unittest.TestCase):
    def test_flags_dmarc_enforced_mismatch(self):
        findings = audit([{"name": "d1", "spf_includes_active_senders": False, "has_dmarc_enforcement": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_aligned(self):
        findings = audit([{"name": "d1", "spf_includes_active_senders": True, "has_dmarc_enforcement": True}])
        self.assertEqual(findings, [])

    def test_medium_without_dmarc(self):
        findings = audit([{"name": "d1", "spf_includes_active_senders": False, "has_dmarc_enforcement": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
