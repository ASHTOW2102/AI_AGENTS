import unittest

from agent import audit


class TestContainerBaseImageStalenessAudit(unittest.TestCase):
    def test_flags_stale_base_with_cves(self):
        findings = audit([{"name": "i1", "base_image_age_days": 300, "known_cves_in_base": 3}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_fresh_base(self):
        findings = audit([{"name": "i1", "base_image_age_days": 10, "known_cves_in_base": 0}])
        self.assertEqual(findings, [])

    def test_medium_for_stale_without_known_cves(self):
        findings = audit([{"name": "i1", "base_image_age_days": 250, "known_cves_in_base": 0}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
