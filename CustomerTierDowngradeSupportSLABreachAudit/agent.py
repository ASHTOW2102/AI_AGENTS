"""Flags open support tickets still tracked against a higher tier's SLA after a customer downgrade."""

from typing import Any


def audit(tickets: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ticket in tickets:
        name = ticket.get("ticket_id", "unknown")
        customer_was_downgraded = ticket.get("customer_tier_downgraded_while_open", False)
        sla_recalculated_after_downgrade = ticket.get("sla_recalculated_after_downgrade", False)
        hours_overdue_on_old_sla = ticket.get("hours_overdue_against_old_tier_sla", 0)

        if not customer_was_downgraded or sla_recalculated_after_downgrade:
            continue

        if hours_overdue_on_old_sla > 0:
            findings.append({
                "severity": "high",
                "issue": (
                    f"Ticket {name} is tracked {hours_overdue_on_old_sla}h overdue against "
                    "the old, higher tier's SLA after the customer was downgraded, inflating "
                    "a breach report for service no longer owed at that level."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"Ticket {name} is still tracked against the prior tier's SLA after the "
                    "customer was downgraded mid-ticket."
                ),
            })
    return findings
