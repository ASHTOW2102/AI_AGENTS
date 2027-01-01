import unittest

from agent import audit


class TestCustomerInvoicePDFGenerationTimeoutSilentFailureAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "pdf_generation_can_timeout": True, "timeout_failure_not_surfaced_to_billing": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "pdf_generation_can_timeout": False, "timeout_failure_not_surfaced_to_billing": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "pdf_generation_can_timeout": True, "timeout_failure_not_surfaced_to_billing": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
