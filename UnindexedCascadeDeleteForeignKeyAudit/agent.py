"""Flags foreign key columns lacking a supporting index on the referencing table."""

from typing import Any


def audit(foreign_keys: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for fk in foreign_keys:
        name = fk.get("constraint_name", "unknown")
        child_table = fk.get("child_table", "")
        child_rows = fk.get("child_table_row_count", 0)
        has_index = fk.get("column_has_index", False)
        has_cascade_delete = fk.get("has_cascade_delete", False)

        if has_index:
            continue

        if has_cascade_delete and child_rows > 100_000:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} on {child_table} ({child_rows} rows) has no index and uses "
                    "ON DELETE CASCADE, so every parent delete triggers a full table scan."
                ),
            })
        elif child_rows > 100_000:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} on {child_table} ({child_rows} rows) has no supporting index, "
                    "making referential integrity checks scan the whole table."
                ),
            })
        elif child_rows > 10_000:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} on {child_table} ({child_rows} rows) has no supporting index."
                ),
            })
    return findings
