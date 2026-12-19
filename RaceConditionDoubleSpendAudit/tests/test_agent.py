import unittest

from agent import audit


class TestRaceConditionDoubleSpendAudit(unittest.TestCase):
    def test_flags_monetary_balance_race(self):
        findings = audit([{"name": "op1", "uses_atomic_decrement": False, "uses_row_lock": False, "affects_monetary_balance": True}])
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_with_row_lock(self):
        findings = audit([{"name": "op1", "uses_atomic_decrement": False, "uses_row_lock": True, "affects_monetary_balance": True}])
        self.assertEqual(findings, [])

    def test_medium_for_nonmonetary_race(self):
        findings = audit([{"name": "op1", "uses_atomic_decrement": False, "uses_row_lock": False, "affects_monetary_balance": False}])
        self.assertEqual(findings[0]["severity"], "medium")


if __name__ == "__main__":
    unittest.main()
