"""Flags CDN origin failover events whose latency exceeds the configured maximum."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("failover_latency_ms", 0)
    limit = resource.get("max_failover_latency_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Origin failover latency of {value} exceeds the configured limit of {limit}."})
    return findings
