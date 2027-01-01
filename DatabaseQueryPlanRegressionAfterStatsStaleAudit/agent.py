"""Audit database queries for plan regressions caused by stale table statistics."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("table_stats_stale", False)
        flag_b = item.get("query_runs_on_hot_path", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Query '{name}' runs against stale table statistics and is on a hot path.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Query '{name}' runs against stale table statistics.",
            })
    return findings
