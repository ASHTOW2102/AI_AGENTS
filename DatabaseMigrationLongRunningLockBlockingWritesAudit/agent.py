"""Flags migrations whose exclusive lock duration exceeds the app's write timeout budget."""

from typing import Any


def audit(migrations: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for migration in migrations:
        name = migration.get("migration_name", "unknown")
        takes_exclusive_lock = migration.get("takes_exclusive_table_lock", False)
        estimated_lock_duration_seconds = migration.get("estimated_lock_duration_seconds", 0)
        app_write_timeout_seconds = migration.get("app_write_timeout_seconds", 30)
        table_is_high_traffic = migration.get("table_is_high_traffic", False)

        if not takes_exclusive_lock or estimated_lock_duration_seconds <= app_write_timeout_seconds:
            continue

        if table_is_high_traffic:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} takes an exclusive lock on a high-traffic table for an estimated "
                    f"{estimated_lock_duration_seconds}s, exceeding the app's "
                    f"{app_write_timeout_seconds}s write timeout, causing a wave of write "
                    "failures during deploy."
                ),
            })
        else:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} takes an exclusive lock for an estimated "
                    f"{estimated_lock_duration_seconds}s, exceeding the app's "
                    f"{app_write_timeout_seconds}s write timeout."
                ),
            })
    return findings
