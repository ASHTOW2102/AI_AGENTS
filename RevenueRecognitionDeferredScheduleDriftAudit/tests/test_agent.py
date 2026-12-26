import unittest

from agent import audit


class TestRevenueRecognitionDeferredScheduleDriftAudit(unittest.TestCase):
    def test_flags_amended_contract_mismatch(self):
        findings = audit([{"contract_id": "c1", "schedule_term_months": 12, "actual_contract_term_months": 24, "contract_was_amended": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_matching(self):
        findings = audit([{"contract_id": "c1", "schedule_term_months": 12, "actual_contract_term_months": 12, "contract_was_amended": True}])
        self.assertEqual(findings, [])

    def test_medium_for_unamended_mismatch(self):
        findings = audit([{"contract_id": "c1", "schedule_term_months": 12, "actual_contract_term_months": 13, "contract_was_amended": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
