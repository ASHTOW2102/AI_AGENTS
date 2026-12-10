"""Flags Envoy proxy clusters without circuit breaker thresholds, risking cascading failure under upstream distress."""
from typing import Any


def audit(cluster: dict) -> list[dict[str, str]]:
    findings = []
    if not cluster.get("max_connections") and not cluster.get("max_pending_requests"):
        findings.append({"severity": "high", "issue": "No circuit breaker thresholds (max_connections/max_pending_requests) configured."})
    if cluster.get("max_retries", 0) > 5:
        findings.append({"severity": "medium", "issue": "Max retries configured above 5, risking retry storms."})
    return findings
