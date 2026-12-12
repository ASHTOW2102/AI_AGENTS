"""Flags reverse proxies observing more spoofed forwarding header attempts than the acceptable threshold."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("spoofed_header_attempts", 0)
    limit = resource.get("max_acceptable_attempts")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Spoofed header attempt count of {value} exceeds the configured limit of {limit}."})
    return findings
