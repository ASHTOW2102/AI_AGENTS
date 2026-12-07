"""Flags VPC peering connections that rely on transitive routing through an intermediate VPC, which cloud providers do not support and silently drops traffic."""
from typing import Any


def audit(peering: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if peering.get("relies_on_transitive_routing"):
        findings.append({"severity": "medium", "issue": "Peering configuration relies on unsupported transitive routing through an intermediate VPC."})
    return findings
