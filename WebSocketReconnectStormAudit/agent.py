"""Audit WebSocket client reconnect logic for storms caused by missing backoff after a server restart."""
from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("name", "<unknown>")
        reconnects_immediately = client.get("reconnects_immediately", False)
        has_jitter = client.get("has_jitter", False)
        fleet_size = client.get("fleet_size", 0)

        if reconnects_immediately and not has_jitter and fleet_size >= 1000:
            findings.append({
                "severity": "high",
                "issue": f"Client '{name}' reconnects immediately with no jitter across a fleet of {fleet_size}, risking a reconnect storm after any server blip.",
            })
        elif reconnects_immediately and not has_jitter:
            findings.append({
                "severity": "medium",
                "issue": f"Client '{name}' reconnects immediately with no jitter.",
            })
    return findings
