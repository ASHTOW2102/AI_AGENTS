"""Audit support-ticket auto-close rules for tickets closed without the customer's issue actually being resolved."""
from typing import Any


def audit(tickets: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for ticket in tickets:
        ticket_id = ticket.get("ticket_id", "<unknown>")
        auto_closed_on_inactivity = ticket.get("auto_closed_on_inactivity", False)
        last_message_was_from_agent = ticket.get("last_message_was_from_agent", False)
        customer_confirmed_resolution = ticket.get("customer_confirmed_resolution", False)

        if auto_closed_on_inactivity and not last_message_was_from_agent and not customer_confirmed_resolution:
            findings.append({
                "severity": "high",
                "issue": f"Ticket '{ticket_id}' auto-closed on inactivity after the customer's own message, with no resolution confirmation.",
            })
        elif auto_closed_on_inactivity and not customer_confirmed_resolution:
            findings.append({
                "severity": "medium",
                "issue": f"Ticket '{ticket_id}' auto-closed on inactivity with no resolution confirmation.",
            })
    return findings
