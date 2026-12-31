import unittest

from agent import audit


class TestCustomerTierDowngradeSupportSLABreachAudit(unittest.TestCase):
    def test_overdue_against_old_sla_is_high(self):
        findings = audit([{
            "ticket_id": "tkt-6612",
            "customer_tier_downgraded_while_open": True,
            "sla_recalculated_after_downgrade": False,
            "hours_overdue_against_old_tier_sla": 4,
        }])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]["severity"], "high")

    def test_no_finding_when_recalculated(self):
        findings = audit([{
            "ticket_id": "tkt-6612",
            "customer_tier_downgraded_while_open": True,
            "sla_recalculated_after_downgrade": True,
            "hours_overdue_against_old_tier_sla": 4,
        }])
        self.assertEqual(findings, [])


if __name__ == "__main__":
    unittest.main()
