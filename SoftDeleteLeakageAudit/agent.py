"""Audit read queries against soft-deletable tables for missing filters."""
from typing import Any


def audit(queries: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for query in queries:
        name = query.get("name", "<unknown>")
        targets_soft_deletable_table = query.get("targets_soft_deletable_table", False)
        filters_deleted_rows = query.get("filters_deleted_rows", True)
        is_user_facing = query.get("is_user_facing", False)

        if targets_soft_deletable_table and not filters_deleted_rows and is_user_facing:
            findings.append({
                "severity": "high",
                "issue": f"User-facing query '{name}' does not filter out soft-deleted rows.",
            })
        elif targets_soft_deletable_table and not filters_deleted_rows:
            findings.append({
                "severity": "medium",
                "issue": f"Query '{name}' does not filter out soft-deleted rows.",
            })
    return findings
