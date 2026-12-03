"""Flags OAuth authorization code flows that do not validate the state parameter, leaving the flow open to CSRF that binds the victim's session to an attacker's authorization code."""
from typing import Any


def audit(client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if client.get("uses_authorization_code_flow") and not client.get("validates_state_parameter"):
        findings.append({"severity": "high", "issue": "Authorization code flow does not validate the state parameter."})
    return findings
