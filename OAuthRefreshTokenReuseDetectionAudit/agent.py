"""Flags OAuth authorization servers issuing rotating refresh tokens with no reuse detection, failing to revoke the token family when an already-used refresh token is replayed."""
from typing import Any


def audit(auth_server: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if auth_server.get("rotates_refresh_tokens") and not auth_server.get("reuse_detection_enabled"):
        findings.append({"severity": "high", "issue": "Refresh tokens rotate but reuse detection is not enabled, failing to revoke a stolen token family."})
    return findings
