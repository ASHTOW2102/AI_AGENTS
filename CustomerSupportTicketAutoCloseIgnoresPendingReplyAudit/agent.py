"""Audit support ticket auto-close timers that ignore a pending agent reply."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("auto_close_on_inactivity_timer", False)
        flag_b = item.get("does_not_check_for_agent_pending_reply", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Ticket auto-close for '{name}' fires on inactivity and does not check for a pending agent reply.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Ticket auto-close for '{name}' fires on inactivity.",
            })
    return findings
