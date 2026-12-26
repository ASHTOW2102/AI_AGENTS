import unittest

from agent import audit


class TestDataAnonymizationReversibleHashAudit(unittest.TestCase):
    def test_flags_small_space_unsalted_hash(self):
        findings = audit([{"name": "phone", "method": "hash", "is_salted": False, "source_value_space_is_small": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_salted(self):
        findings = audit([{"name": "phone", "method": "hash", "is_salted": True, "source_value_space_is_small": True}])
        self.assertEqual(findings, [])

    def test_medium_for_large_space_unsalted_hash(self):
        findings = audit([{"name": "uuid", "method": "hash", "is_salted": False, "source_value_space_is_small": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
