"""Flags Docker Compose services exposing debugger or profiler ports to the host network in non-dev environments."""
from typing import Any


def audit(service: dict) -> list[dict[str, str]]:
    findings = []
    debug_ports = {5678, 9229, 2345, 5005}
    exposed = set(service.get("exposed_ports", []))
    hit = exposed & debug_ports
    if hit and service.get("environment") != "development":
        findings.append({"severity": "high", "issue": f"Debug port(s) {sorted(hit)} exposed in a non-development environment."})
    return findings
