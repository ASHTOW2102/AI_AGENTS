import unittest

from agent import audit


class TestTLSCertificateChainIncompleteAudit(unittest.TestCase):
    def test_flags_incomplete_chain_near_expiry(self):
        findings = audit([{"name": "e1", "serves_intermediate_chain": False, "days_to_expiry": 10}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_full_chain(self):
        findings = audit([{"name": "e1", "serves_intermediate_chain": True, "days_to_expiry": 5}])
        self.assertEqual(findings, [])

    def test_medium_for_incomplete_chain_far_from_expiry(self):
        findings = audit([{"name": "e1", "serves_intermediate_chain": False, "days_to_expiry": 200}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
