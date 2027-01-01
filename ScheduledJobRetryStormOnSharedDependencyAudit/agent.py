"""Audit scheduled jobs for retry storms against a shared dependency."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("shares_dependency_with_many_jobs", False)
        flag_b = item.get("retry_backoff_too_short", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Job '{name}' shares a dependency with many other jobs and retries with too short a backoff.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Job '{name}' shares a dependency with many other jobs.",
            })
    return findings
