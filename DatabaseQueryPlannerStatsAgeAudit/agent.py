"""Flags tables whose query planner statistics have not been refreshed within the configured max age, risking the optimizer choosing a poor execution plan based on stale row estimates."""
from typing import Any


def audit(table: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    stats_age_hours = table.get("stats_age_hours", 0)
    max_age_hours = table.get("max_stats_age_hours")
    if max_age_hours and stats_age_hours > max_age_hours:
        findings.append({"severity": "medium", "issue": f"Planner statistics are {stats_age_hours}h old, exceeding the {max_age_hours}h freshness threshold."})
    return findings
