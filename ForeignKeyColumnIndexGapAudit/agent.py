"""Audit foreign-key columns for missing supporting indexes."""
from typing import Any


def audit(foreign_keys: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for fk in foreign_keys:
        column = fk.get("column", "<unknown>")
        has_index = fk.get("has_index", False)
        parent_table_row_estimate = fk.get("parent_table_row_estimate", 0)

        if not has_index and parent_table_row_estimate >= 1_000_000:
            findings.append({
                "severity": "high",
                "issue": f"Foreign key '{column}' has no index against a parent table of ~{parent_table_row_estimate} rows.",
            })
        elif not has_index:
            findings.append({
                "severity": "medium",
                "issue": f"Foreign key '{column}' has no supporting index.",
            })
    return findings
