"""Flags message queue consumers configured with a prefetch count above the safe processing capacity."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("prefetch_count", 0)
    limit = resource.get("max_safe_prefetch_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Prefetch count of {value} exceeds the configured limit of {limit}."})
    return findings
