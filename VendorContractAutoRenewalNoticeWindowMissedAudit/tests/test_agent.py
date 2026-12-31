import unittest

from agent import audit


class TestVendorContractAutoRenewalNoticeWindowMissedAudit(unittest.TestCase):
    def test_imminent_deadline_high_value_is_high(self):
        findings = audit([{
            "vendor_name": "cloud-storage-provider",
            "has_auto_renewal_clause": True,
            "days_until_cancellation_notice_deadline": 10,
            "internal_review_scheduled": False,
            "annual_contract_value": 120000.0,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_review_scheduled(self):
        findings = audit([{
            "vendor_name": "cloud-storage-provider",
            "has_auto_renewal_clause": True,
            "days_until_cancellation_notice_deadline": 10,
            "internal_review_scheduled": True,
            "annual_contract_value": 120000.0,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
