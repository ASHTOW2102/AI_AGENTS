"""Audit OAuth client configurations for refresh tokens that never rotate on use."""
from typing import Any


def audit(clients: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for client in clients:
        name = client.get("name", "<unknown>")
        rotates_on_use = client.get("rotates_on_use", False)
        refresh_token_lifetime_days = client.get("refresh_token_lifetime_days", 0)
        detects_reuse = client.get("detects_reuse", False)

        if not rotates_on_use and refresh_token_lifetime_days >= 90:
            findings.append({
                "severity": "high",
                "issue": f"Client '{name}' issues refresh tokens valid {refresh_token_lifetime_days}d with no rotation-on-use.",
            })
        elif not rotates_on_use and not detects_reuse:
            findings.append({
                "severity": "medium",
                "issue": f"Client '{name}' does not rotate refresh tokens on use and has no reuse detection.",
            })
    return findings
