"""Audit service health check endpoints that ignore downstream dependency status."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("health_check_ignores_dependency_status", False)
        flag_b = item.get("used_by_load_balancer_for_routing", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Health check for '{name}' ignores dependency status and is used by the load balancer for routing.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Health check for '{name}' ignores dependency status.",
            })
    return findings
