"""Flags OAuth clients using refresh tokens that are not rotated on use, so a single leaked refresh token stays valid for its entire lifetime."""
from typing import Any


def audit(client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if client.get("uses_refresh_tokens") and not client.get("rotates_refresh_token_on_use"):
        findings.append({"severity": "high", "issue": "Refresh tokens are not rotated on use."})
    return findings
