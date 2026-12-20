import unittest

from agent import audit


class TestProtoFieldNumberReuseAudit(unittest.TestCase):
    def test_flags_reused_deleted_field(self):
        findings = audit([{"message_name": "M1", "field_number": 3, "was_previously_deleted": True, "is_reserved": False}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_for_new_field(self):
        findings = audit([{"message_name": "M1", "field_number": 7, "was_previously_deleted": False}])
        self.assertEqual(findings, [])

    def test_no_finding_when_reserved(self):
        findings = audit([{"message_name": "M1", "field_number": 3, "was_previously_deleted": True, "is_reserved": True}])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
