"""Audit scheduled tasks for timezone-naive storage."""
from typing import Any


def audit(scheduled_tasks: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for task in scheduled_tasks:
        name = task.get("name", "<unknown>")
        stores_timezone = task.get("stores_timezone", True)
        observes_daylight_saving = task.get("observes_daylight_saving", False)

        if not stores_timezone and observes_daylight_saving:
            findings.append({
                "severity": "high",
                "issue": f"Task '{name}' stores a naive local time in a region that observes daylight saving.",
            })
        elif not stores_timezone:
            findings.append({
                "severity": "medium",
                "issue": f"Task '{name}' stores a naive local time with no timezone.",
            })
    return findings
