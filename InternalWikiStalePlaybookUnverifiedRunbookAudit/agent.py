"""Flags incident runbooks unverified against the system since a major related change."""

from typing import Any


def audit(runbooks: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for runbook in runbooks:
        name = runbook.get("runbook_name", "unknown")
        verified_since_last_major_change = runbook.get("verified_since_last_related_major_change", False)
        covers_production_critical_service = runbook.get("covers_production_critical_service", False)
        days_since_major_change = runbook.get("days_since_last_major_change", 0)

        if verified_since_last_major_change:
            continue

        if covers_production_critical_service and days_since_major_change > 60:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} covers a production-critical service and hasn't been verified "
                    f"since a major related change {days_since_major_change} days ago, risking "
                    "stale instructions mid-incident."
                ),
            })
        elif covers_production_critical_service:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} covers a production-critical service and hasn't been verified "
                    "since the last major related change."
                ),
            })
        else:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} hasn't been verified since the last major related change."
                ),
            })
    return findings
