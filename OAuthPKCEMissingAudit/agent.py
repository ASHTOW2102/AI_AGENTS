"""Flags OAuth authorization code flows for public clients that omit PKCE, leaving the flow vulnerable to authorization code interception."""
from typing import Any


def audit(oauth_client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if oauth_client.get("is_public_client") and not oauth_client.get("pkce_enabled"):
        findings.append({"severity": "high", "issue": "Public OAuth client does not use PKCE, risking authorization code interception."})
    return findings
