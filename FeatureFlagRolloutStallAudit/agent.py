"""Flags feature flag rollouts that have stalled at a partial percentage longer than the acceptable period."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("days_stalled", 0)
    limit = resource.get("max_days_stalled")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Days rollout has stalled of {value} exceeds the configured limit of {limit}."})
    return findings
