"""Flags edge cache deployments whose hit ratio has dropped more than the acceptable threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("hit_ratio_drop_pct", 0)
    limit = resource.get("max_acceptable_drop_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Cache hit ratio drop of {value} exceeds the configured limit of {limit}."})
    return findings
