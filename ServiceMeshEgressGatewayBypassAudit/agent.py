"""Flags service mesh configurations that permit direct outbound traffic from workloads without routing through the egress gateway, bypassing centralized egress policy enforcement."""
from typing import Any


def audit(mesh_config: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if mesh_config.get("direct_outbound_allowed") and mesh_config.get("egress_gateway_configured"):
        findings.append({"severity": "medium", "issue": "Workloads can bypass the egress gateway with direct outbound traffic, evading egress policy."})
    return findings
