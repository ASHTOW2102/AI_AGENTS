import unittest

from agent import audit


class TestCronJobOverlapMutualExclusionGapAudit(unittest.TestCase):
    def test_overrun_mutating_job_no_lock_is_high(self):
        findings = audit([{
            "job_name": "ledger-reconciliation",
            "schedule_interval_minutes": 15,
            "p99_duration_minutes": 18,
            "has_mutual_exclusion_lock": False,
            "mutates_shared_state": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_locked(self):
        findings = audit([{
            "job_name": "ledger-reconciliation",
            "schedule_interval_minutes": 15,
            "p99_duration_minutes": 18,
            "has_mutual_exclusion_lock": True,
            "mutates_shared_state": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
