"""Flags databases whose observed deadlock rate per hour exceeds the configured acceptable threshold, indicating contention that needs investigation."""
from typing import Any


def audit(database: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    deadlocks_per_hour = database.get("deadlocks_per_hour", 0)
    threshold = database.get("max_acceptable_deadlocks_per_hour")
    if threshold and deadlocks_per_hour > threshold:
        findings.append({"severity": "medium", "issue": f"Deadlock rate ({deadlocks_per_hour}/hr) exceeds the acceptable threshold ({threshold}/hr)."})
    return findings
