"""Flags VPC peering connections that allow transitive routing to an untrusted peer network, extending network trust further than intended."""
from typing import Any


def audit(peering: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if peering.get("allows_transitive_routing") and peering.get("peer_network_trust_level") == "untrusted":
        findings.append({"severity": "high", "issue": "Peering allows transitive routing to an untrusted peer network."})
    return findings
