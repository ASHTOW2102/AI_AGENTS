"""Flags OAuth device authorization flow implementations with no polling interval enforcement, letting a client poll the token endpoint far faster than the issued interval and exhaust rate limits."""
from typing import Any


def audit(device_flow: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not device_flow.get("enforces_polling_interval"):
        findings.append({"severity": "medium", "issue": "Device flow does not enforce the issued polling interval, allowing clients to flood the token endpoint."})
    return findings
