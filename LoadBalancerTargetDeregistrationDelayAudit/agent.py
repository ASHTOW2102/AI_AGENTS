"""Flags target groups with a deregistration delay longer than the client's request timeout, causing clients to hit connection errors during deploys as old targets are drained too slowly or too abruptly misaligned with timeouts."""
from typing import Any


def audit(target_group: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    deregistration_delay = target_group.get("deregistration_delay_seconds", 0)
    client_timeout = target_group.get("client_request_timeout_seconds")
    if client_timeout and deregistration_delay < client_timeout:
        findings.append({"severity": "medium", "issue": "Deregistration delay is shorter than the client request timeout, risking dropped in-flight requests during deploys."})
    return findings
