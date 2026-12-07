"""Flags WebSocket servers that accept the upgrade handshake without validating the Origin header, allowing a malicious page to open a cross-site WebSocket connection."""
from typing import Any


def audit(websocket_server: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not websocket_server.get("validates_origin_header"):
        findings.append({"severity": "high", "issue": "WebSocket server does not validate the Origin header, allowing cross-site WebSocket hijacking."})
    return findings
