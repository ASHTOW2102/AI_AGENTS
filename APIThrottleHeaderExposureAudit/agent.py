"""Flags API responses exposing more internal throttling headers than the allowed count."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("exposed_internal_headers", 0)
    limit = resource.get("max_allowed_exposed_headers")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Exposed internal header count of {value} exceeds the configured limit of {limit}."})
    return findings
