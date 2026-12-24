import unittest

from agent import audit


class TestChaosExperimentBlastRadiusUnboundedAudit(unittest.TestCase):
    def test_flags_no_blast_radius_limit(self):
        findings = audit([{"name": "e1", "has_blast_radius_limit": False, "targets_production": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_contained(self):
        findings = audit([{"name": "e1", "has_blast_radius_limit": True, "targets_production": True, "has_auto_abort": True}])
        self.assertEqual(findings, [])

    def test_medium_for_no_auto_abort(self):
        findings = audit([{"name": "e1", "has_blast_radius_limit": True, "targets_production": True, "has_auto_abort": False}])
        self.assertEqual(findings[0]["severity"], "medium")

    def test_no_finding_outside_production(self):
        findings = audit([{"name": "e1", "has_blast_radius_limit": False, "targets_production": False, "has_auto_abort": False}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
