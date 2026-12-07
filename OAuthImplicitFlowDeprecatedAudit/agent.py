"""Flags OAuth clients still configured to use the deprecated implicit grant flow, which exposes access tokens in the URL fragment with no client authentication."""
from typing import Any


def audit(oauth_client: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if oauth_client.get("grant_type") == "implicit":
        findings.append({"severity": "high", "issue": "Client uses the deprecated implicit grant flow, exposing tokens in the URL fragment."})
    return findings
