"""Flags Kubernetes namespaces whose resource quota usage has exceeded the safe operating threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("quota_usage_pct", 0)
    limit = resource.get("max_safe_quota_usage_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Resource quota usage of {value} exceeds the configured limit of {limit}."})
    return findings
