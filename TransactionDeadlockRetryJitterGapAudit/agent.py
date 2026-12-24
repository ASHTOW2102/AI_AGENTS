"""Audit database transaction retry logic for deadlock retries that lack backoff or jitter."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        deadlock_rate_per_hour = job.get("deadlock_rate_per_hour", 0)
        retries_immediately = job.get("retries_immediately", False)
        has_jitter = job.get("has_jitter", False)

        if retries_immediately and not has_jitter and deadlock_rate_per_hour >= 20:
            findings.append({
                "severity": "high",
                "issue": f"Job '{name}' retries deadlocks immediately with no jitter at {deadlock_rate_per_hour}/hr, risking a retry storm.",
            })
        elif retries_immediately and not has_jitter:
            findings.append({
                "severity": "medium",
                "issue": f"Job '{name}' retries deadlocked transactions immediately with no backoff jitter.",
            })
    return findings
