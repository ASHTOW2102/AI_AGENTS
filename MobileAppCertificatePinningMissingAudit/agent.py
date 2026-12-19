"""Audit mobile network clients for missing certificate pinning."""
from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("name", "<unknown>")
        pins_certificate = client.get("pins_certificate", False)
        carries_auth_tokens = client.get("carries_auth_tokens", False)
        carries_payment_data = client.get("carries_payment_data", False)

        if not pins_certificate and (carries_auth_tokens or carries_payment_data):
            findings.append({
                "severity": "high",
                "issue": f"Client '{name}' carries sensitive data without certificate pinning.",
            })
        elif not pins_certificate:
            findings.append({
                "severity": "low",
                "issue": f"Client '{name}' does not pin its TLS certificate.",
            })
    return findings
