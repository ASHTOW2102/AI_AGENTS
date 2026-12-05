"""Flags tables whose dead-row ratio has exceeded the configured bloat threshold, wasting storage and slowing sequential scans."""
from typing import Any


def audit(table: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    dead_row_ratio = table.get("dead_row_ratio", 0)
    threshold = table.get("bloat_threshold_ratio")
    if threshold and dead_row_ratio > threshold:
        findings.append({"severity": "medium", "issue": f"Dead row ratio ({dead_row_ratio}) exceeds the bloat threshold ({threshold})."})
    return findings
