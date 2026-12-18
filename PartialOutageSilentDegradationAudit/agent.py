"""Audit fallback behavior during dependency outages for silent degradation."""
from typing import Any


def audit(services: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for service in services:
        name = service.get("name", "<unknown>")
        falls_back_on_dependency_failure = service.get("falls_back_on_dependency_failure", False)
        raises_alert_on_fallback = service.get("raises_alert_on_fallback", False)
        fallback_uses_stale_data = service.get("fallback_uses_stale_data", False)

        if falls_back_on_dependency_failure and not raises_alert_on_fallback and fallback_uses_stale_data:
            findings.append({
                "severity": "high",
                "issue": f"Service '{name}' silently serves stale fallback data during outages with no alert.",
            })
        elif falls_back_on_dependency_failure and not raises_alert_on_fallback:
            findings.append({
                "severity": "medium",
                "issue": f"Service '{name}' falls back silently on dependency failure with no alert.",
            })
    return findings
