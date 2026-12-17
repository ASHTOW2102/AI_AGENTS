import unittest

from agent import audit


class TestPaginationCursorLeakAudit(unittest.TestCase):
    def test_flags_public_endpoint_leaking_ids(self):
        findings = audit([{"name": "e1", "cursor_is_opaque": False, "exposes_internal_id": True, "is_public": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_opaque_cursor(self):
        findings = audit([{"name": "e1", "cursor_is_opaque": True}])
        self.assertEqual(findings, [])

    def test_medium_for_internal_endpoint(self):
        findings = audit([{"name": "e1", "cursor_is_opaque": False, "is_public": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
