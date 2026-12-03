"""Flags sunset API versions that give clients no advance notification, leaving integrators to discover the shutdown only when their calls start failing."""
from typing import Any


def audit(api: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if api.get("is_sunset") and not api.get("notifies_clients_before_sunset"):
        findings.append({"severity": "high", "issue": "Sunset API version gives clients no advance notification."})
    return findings
