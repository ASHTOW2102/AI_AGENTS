"""Flags DNS zones with DNSSEC signing enabled but validation not enforced by resolvers, leaving spoofed responses undetected despite the signatures existing."""
from typing import Any


def audit(zone: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if zone.get("dnssec_signing_enabled") and not zone.get("dnssec_validation_enforced"):
        findings.append({"severity": "medium", "issue": "DNSSEC signing is enabled but validation is not enforced by resolvers."})
    return findings
