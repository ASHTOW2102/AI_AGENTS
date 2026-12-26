"""Audit scheduled API key rotation policies against long-running jobs that cache credentials at startup."""
from typing import Any


def audit(jobs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for job in jobs:
        name = job.get("name", "<unknown>")
        caches_credentials_at_startup = job.get("caches_credentials_at_startup", False)
        typical_runtime_hours = job.get("typical_runtime_hours", 0)
        key_rotation_interval_hours = job.get("key_rotation_interval_hours", 9999)

        if caches_credentials_at_startup and typical_runtime_hours > key_rotation_interval_hours:
            findings.append({
                "severity": "high",
                "issue": f"Job '{name}' runs {typical_runtime_hours}h but caches credentials at startup while keys rotate every {key_rotation_interval_hours}h, risking mid-run auth failure.",
            })
        elif caches_credentials_at_startup and typical_runtime_hours >= key_rotation_interval_hours * 0.75:
            findings.append({
                "severity": "medium",
                "issue": f"Job '{name}' runs close to the {key_rotation_interval_hours}h key rotation interval while caching credentials at startup.",
            })
    return findings
