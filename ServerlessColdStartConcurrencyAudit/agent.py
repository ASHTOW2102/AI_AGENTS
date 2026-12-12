"""Flags serverless functions experiencing more simultaneous cold starts than the configured concurrency ceiling."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("concurrent_cold_starts", 0)
    limit = resource.get("max_concurrent_cold_starts")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Concurrent cold starts of {value} exceeds the configured limit of {limit}."})
    return findings
