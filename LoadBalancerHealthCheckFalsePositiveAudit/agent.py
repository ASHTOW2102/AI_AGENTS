"""Audit load-balancer health checks for shallow liveness-only coverage."""
from typing import Any


def audit(health_checks: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for check in health_checks:
        name = check.get("name", "<unknown>")
        checks_downstream_dependencies = check.get("checks_downstream_dependencies", False)
        critical_dependency_count = check.get("critical_dependency_count", 0)

        if not checks_downstream_dependencies and critical_dependency_count >= 2:
            findings.append({
                "severity": "high",
                "issue": f"Health check '{name}' ignores {critical_dependency_count} critical downstream dependencies.",
            })
        elif not checks_downstream_dependencies and critical_dependency_count >= 1:
            findings.append({
                "severity": "medium",
                "issue": f"Health check '{name}' ignores its downstream dependency.",
            })
    return findings
