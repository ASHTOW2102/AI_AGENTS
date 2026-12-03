"""Flags NAT gateways confined to a single availability zone with no redundant gateway, making that zone's outage take down all outbound connectivity for every AZ routed through it."""
from typing import Any


def audit(nat: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if nat.get("spans_single_az") and not nat.get("has_redundant_nat_gateway"):
        findings.append({"severity": "high", "issue": "NAT gateway is confined to a single AZ with no redundant gateway."})
    return findings
