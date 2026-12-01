"""Flags DNS resolvers that do not validate DNSSEC signatures, leaving clients open to cache poisoning and spoofed responses."""
from typing import Any


def audit(resolver: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not resolver.get("validates_dnssec"):
        findings.append({"severity": "medium", "issue": "Resolver does not validate DNSSEC signatures."})
    return findings
