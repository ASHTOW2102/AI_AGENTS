"""Audit async background tasks for silently swallowed exceptions."""
from typing import Any


def audit(tasks: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for task in tasks:
        name = task.get("name", "<unknown>")
        exceptions_logged = task.get("exceptions_logged", True)
        is_fire_and_forget = task.get("is_fire_and_forget", False)
        failures_last_week = task.get("failures_last_week", 0)

        if not exceptions_logged and is_fire_and_forget and failures_last_week > 0:
            findings.append({
                "severity": "high",
                "issue": f"Task '{name}' is fire-and-forget with {failures_last_week} unobserved failures last week.",
            })
        elif not exceptions_logged:
            findings.append({
                "severity": "medium",
                "issue": f"Task '{name}' does not log exceptions.",
            })
    return findings
