"""Audit incident postmortem action items for ones that have gone stale without being closed."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        days_open = item.get("days_open", 0)
        is_closed = item.get("is_closed", False)
        prevents_recurrence = item.get("prevents_recurrence", False)

        if not is_closed and prevents_recurrence and days_open >= 90:
            findings.append({
                "severity": "high",
                "issue": f"Action item '{name}' that prevents incident recurrence has been open {days_open}d.",
            })
        elif not is_closed and days_open >= 90:
            findings.append({
                "severity": "medium",
                "issue": f"Action item '{name}' has been open {days_open}d without being closed.",
            })
    return findings
