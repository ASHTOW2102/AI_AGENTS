import unittest

from agent import audit


class TestServiceAccountKeyNeverRotatedSinceCreationAudit(unittest.TestCase):
    def test_old_broad_production_key_is_high(self):
        findings = audit([{
            "key_identifier": "sa-key-deploy-bot",
            "age_days": 900,
            "ever_rotated": False,
            "grants_broad_permissions": True,
            "used_in_production": True,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_rotated(self):
        findings = audit([{
            "key_identifier": "sa-key-deploy-bot",
            "age_days": 900,
            "ever_rotated": True,
            "grants_broad_permissions": True,
            "used_in_production": True,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
