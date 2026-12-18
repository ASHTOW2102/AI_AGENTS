"""Audit WebSocket endpoints for missing Origin validation."""
from typing import Any


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        validates_origin = endpoint.get("validates_origin", False)
        requires_authentication = endpoint.get("requires_authentication", False)

        if not validates_origin and requires_authentication:
            findings.append({
                "severity": "high",
                "issue": f"Authenticated WebSocket endpoint '{name}' does not validate the Origin header.",
            })
        elif not validates_origin:
            findings.append({
                "severity": "medium",
                "issue": f"WebSocket endpoint '{name}' does not validate the Origin header.",
            })
    return findings
