"""Flags webhook retry backoff configurations whose maximum delay exceeds the configured cap."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("backoff_seconds", 0)
    limit = resource.get("max_backoff_seconds")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Webhook retry backoff of {value} exceeds the configured limit of {limit}."})
    return findings
