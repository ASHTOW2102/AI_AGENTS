"""Audit third-party API integrations for deprecation notices that are not being tracked anywhere."""
from typing import Any


def audit(integrations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for integ in integrations:
        name = integ.get("name", "<unknown>")
        deprecation_announced = integ.get("deprecation_announced", False)
        days_until_sunset = integ.get("days_until_sunset", 9999)
        tracked_in_backlog = integ.get("tracked_in_backlog", False)

        if deprecation_announced and not tracked_in_backlog and days_until_sunset <= 90:
            findings.append({
                "severity": "high",
                "issue": f"Integration '{name}' sunsets in {days_until_sunset}d and is not tracked in any migration backlog.",
            })
        elif deprecation_announced and not tracked_in_backlog:
            findings.append({
                "severity": "medium",
                "issue": f"Integration '{name}' has an announced deprecation but is not tracked in any migration backlog.",
            })
    return findings
