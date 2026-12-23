"""Audit database index statistics for bloated indexes wasting storage and write throughput."""
from typing import Any


def audit(indexes: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for idx in indexes:
        name = idx.get("name", "<unknown>")
        bloat_ratio = idx.get("bloat_ratio", 0.0)
        scans_last_30_days = idx.get("scans_last_30_days", 1)
        has_reindex_schedule = idx.get("has_reindex_schedule", False)

        if not has_reindex_schedule and bloat_ratio >= 3.0:
            findings.append({
                "severity": "high",
                "issue": f"Index '{name}' is {bloat_ratio}x bloated with no scheduled reindex.",
            })
        elif not has_reindex_schedule and scans_last_30_days == 0 and bloat_ratio >= 1.5:
            findings.append({
                "severity": "medium",
                "issue": f"Index '{name}' is {bloat_ratio}x bloated and unused in the last 30 days.",
            })
    return findings
