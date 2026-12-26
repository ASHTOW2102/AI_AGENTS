"""Audit service deployment health checks for ones that pass before dependent connections are actually established."""
from typing import Any


def audit(services: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for svc in services:
        name = svc.get("name", "<unknown>")
        health_check_verifies_dependencies = svc.get("health_check_verifies_dependencies", False)
        receives_traffic_on_pass = svc.get("receives_traffic_on_pass", False)
        has_cold_dependency_warmup = svc.get("has_cold_dependency_warmup", False)

        if receives_traffic_on_pass and not health_check_verifies_dependencies and not has_cold_dependency_warmup:
            findings.append({
                "severity": "high",
                "issue": f"Service '{name}' receives traffic as soon as its health check passes, but the check never verifies dependency connections are ready.",
            })
        elif receives_traffic_on_pass and not health_check_verifies_dependencies:
            findings.append({
                "severity": "medium",
                "issue": f"Service '{name}' health check does not verify dependency connections before passing.",
            })
    return findings
