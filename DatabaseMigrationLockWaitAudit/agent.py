"""Audit schema migrations for lock contention during peak traffic."""
from typing import Any


def audit(migrations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for migration in migrations:
        name = migration.get("name", "<unknown>")
        estimated_lock_seconds = migration.get("estimated_lock_seconds", 0)
        scheduled_during_peak = migration.get("scheduled_during_peak", False)
        uses_online_schema_change = migration.get("uses_online_schema_change", False)

        if estimated_lock_seconds > 5 and scheduled_during_peak and not uses_online_schema_change:
            findings.append({
                "severity": "high",
                "issue": f"Migration '{name}' holds a table lock for ~{estimated_lock_seconds}s during peak traffic.",
            })
        elif estimated_lock_seconds > 5 and not uses_online_schema_change:
            findings.append({
                "severity": "medium",
                "issue": f"Migration '{name}' holds a table lock for ~{estimated_lock_seconds}s without an online schema change.",
            })
    return findings
