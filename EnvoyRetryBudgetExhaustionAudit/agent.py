"""Flags Envoy clusters whose retry budget usage has exceeded the configured ceiling."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("retry_budget_used_pct", 0)
    limit = resource.get("max_retry_budget_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Retry budget usage of {value} exceeds the configured limit of {limit}."})
    return findings
