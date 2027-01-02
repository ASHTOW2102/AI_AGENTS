"""Audit bulk delete API endpoints for missing preview confirmation."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("bulk_delete_accepts_wildcard_filter", False)
        flag_b = item.get("no_preview_count_returned", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Bulk delete endpoint '{name}' accepts a wildcard filter with no preview count returned.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Bulk delete endpoint '{name}' accepts a wildcard filter.",
            })
    return findings
