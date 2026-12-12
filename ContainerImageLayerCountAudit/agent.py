"""Flags container images with more layers than the recommended maximum, slowing pulls and builds."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("layer_count", 0)
    limit = resource.get("max_recommended_layers")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Image layer count of {value} exceeds the configured limit of {limit}."})
    return findings
