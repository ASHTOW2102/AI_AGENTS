"""Flags personalized, cacheable responses whose Vary header does not include the authorization dimension, letting a CDN serve one user's personalized response to another."""
from typing import Any


def audit(cdn_response: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if cdn_response.get("is_personalized") and cdn_response.get("cacheable") and not cdn_response.get("vary_header_includes_auth"):
        findings.append({"severity": "high", "issue": "Personalized response is cacheable with no Vary header covering the auth dimension."})
    return findings
