"""Audit scheduled jobs for run-duration overlap with their own schedule."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        interval_minutes = job.get("interval_minutes")
        avg_duration_minutes = job.get("avg_duration_minutes", 0)
        has_overlap_guard = job.get("has_overlap_guard", False)

        if not interval_minutes:
            continue

        if avg_duration_minutes > interval_minutes and not has_overlap_guard:
            findings.append({
                "severity": "high",
                "issue": f"Job '{name}' averages {avg_duration_minutes}m runs on a {interval_minutes}m schedule with no overlap guard.",
            })
        elif avg_duration_minutes > interval_minutes * 0.8 and not has_overlap_guard:
            findings.append({
                "severity": "medium",
                "issue": f"Job '{name}' is approaching its own scheduling interval in run duration.",
            })
    return findings
