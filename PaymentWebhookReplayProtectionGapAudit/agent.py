"""Audit inbound payment-provider webhook handlers for missing replay protection."""
from typing import Any


def audit(handlers: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for handler in handlers:
        name = handler.get("name", "<unknown>")
        dedupes_by_event_id = handler.get("dedupes_by_event_id", False)
        triggers_fund_movement = handler.get("triggers_fund_movement", False)
        verifies_signature = handler.get("verifies_signature", True)

        if triggers_fund_movement and not dedupes_by_event_id:
            findings.append({
                "severity": "high",
                "issue": f"Webhook handler '{name}' triggers fund movement without deduplicating by event ID, risking a replayed event double-processing a payment.",
            })
        elif not verifies_signature:
            findings.append({
                "severity": "medium",
                "issue": f"Webhook handler '{name}' does not verify the provider's signature.",
            })
    return findings
