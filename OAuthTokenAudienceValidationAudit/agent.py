"""Flags OAuth resource servers that accept access tokens without validating the \"aud\" claim, allowing a token minted for one service to be replayed against another."""
from typing import Any


def audit(resource_server: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not resource_server.get("validates_audience_claim"):
        findings.append({"severity": "high", "issue": "Resource server does not validate the token audience claim, allowing cross-service token replay."})
    return findings
