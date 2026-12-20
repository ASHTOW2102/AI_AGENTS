"""Audit service shutdown handling for missing in-flight request draining."""
from typing import Any


def audit(services: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for service in services:
        name = service.get("name", "<unknown>")
        drains_in_flight_requests = service.get("drains_in_flight_requests", False)
        avg_request_duration_ms = service.get("avg_request_duration_ms", 0)
        deploy_frequency_per_day = service.get("deploy_frequency_per_day", 0)

        if not drains_in_flight_requests and deploy_frequency_per_day >= 5:
            findings.append({
                "severity": "high",
                "issue": f"Service '{name}' deploys {deploy_frequency_per_day}x/day without draining in-flight requests on shutdown.",
            })
        elif not drains_in_flight_requests and avg_request_duration_ms >= 500:
            findings.append({
                "severity": "medium",
                "issue": f"Service '{name}' does not drain in-flight requests on shutdown.",
            })
    return findings
