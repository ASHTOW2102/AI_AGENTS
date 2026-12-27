"""Flags cron jobs that can overlap with themselves because of no lock and a run duration near the interval."""

from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("job_name", "unknown")
        schedule_interval_minutes = job.get("schedule_interval_minutes", 0)
        p99_duration_minutes = job.get("p99_duration_minutes", 0)
        has_mutual_exclusion_lock = job.get("has_mutual_exclusion_lock", False)
        mutates_shared_state = job.get("mutates_shared_state", False)

        if has_mutual_exclusion_lock or schedule_interval_minutes == 0:
            continue

        if p99_duration_minutes >= schedule_interval_minutes and mutates_shared_state:
            findings.append({
                "severity": "high",
                "issue": (
                    f"{name} has a p99 duration of {p99_duration_minutes}m against a "
                    f"{schedule_interval_minutes}m schedule with no lock, and mutates shared "
                    "state, risking concurrent overlapping runs corrupting data."
                ),
            })
        elif p99_duration_minutes >= schedule_interval_minutes:
            findings.append({
                "severity": "medium",
                "issue": (
                    f"{name} has a p99 duration of {p99_duration_minutes}m against a "
                    f"{schedule_interval_minutes}m schedule with no mutual-exclusion lock."
                ),
            })
        elif p99_duration_minutes >= schedule_interval_minutes * 0.8:
            findings.append({
                "severity": "low",
                "issue": (
                    f"{name} p99 duration ({p99_duration_minutes}m) is approaching its "
                    f"{schedule_interval_minutes}m schedule interval with no lock in place."
                ),
            })
    return findings
