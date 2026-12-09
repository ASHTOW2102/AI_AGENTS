"""Flags scheduled cron jobs whose expected run durations overlap with the next scheduled invocation."""
from typing import Any


def audit(job: dict) -> list[dict[str, str]]:
    findings = []
    interval = job.get("interval_seconds")
    duration = job.get("expected_duration_seconds")
    if interval and duration and duration > interval:
        findings.append({"severity": "high", "issue": f"Expected duration {duration}s exceeds schedule interval {interval}s, causing overlap."})
    if not job.get("overlap_protection"):
        findings.append({"severity": "low", "issue": "No overlap protection (lock/mutex) configured for this job."})
    return findings
