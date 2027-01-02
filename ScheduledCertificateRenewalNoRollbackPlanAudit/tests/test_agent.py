import unittest

from agent import audit


class TestScheduledCertificateRenewalNoRollbackPlanAudit(unittest.TestCase):
    def test_high_when_both_flags_set(self):
        findings = audit([{"name": "x1", "renewal_is_fully_automated": True, "no_rollback_to_prior_cert_defined": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_flag_a_clear(self):
        findings = audit([{"name": "x1", "renewal_is_fully_automated": False, "no_rollback_to_prior_cert_defined": True}])
        self.assertEqual(findings, [])

    def test_medium_when_only_flag_a_set(self):
        findings = audit([{"name": "x1", "renewal_is_fully_automated": True, "no_rollback_to_prior_cert_defined": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
