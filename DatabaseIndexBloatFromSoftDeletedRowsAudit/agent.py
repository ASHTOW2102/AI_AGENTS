"""Audit database tables for index bloat caused by unfiltered soft-deleted rows."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("soft_delete_ratio_high", False)
        flag_b = item.get("index_excludes_deleted_filter", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Table '{name}' has a high soft-delete ratio and its indexes do not filter out deleted rows.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Table '{name}' has a high soft-delete ratio.",
            })
    return findings
