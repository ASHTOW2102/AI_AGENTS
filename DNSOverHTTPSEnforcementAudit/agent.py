"""Flags networks that allow endpoints to use arbitrary DNS-over-HTTPS resolvers, bypassing network-level DNS filtering and monitoring entirely."""
from typing import Any


def audit(network: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if network.get("allows_arbitrary_doh_resolvers"):
        findings.append({"severity": "medium", "issue": "Network allows arbitrary DNS-over-HTTPS resolvers, bypassing DNS filtering/monitoring."})
    return findings
