"""Flags VPC route tables with route propagation enabled from an untrusted or unexpected source, allowing unintended network paths to be injected."""
from typing import Any


def audit(route_table: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if route_table.get("propagation_enabled") and not route_table.get("propagation_source_allowlisted"):
        findings.append({"severity": "high", "issue": "Route propagation is enabled from a source that is not allowlisted."})
    return findings
