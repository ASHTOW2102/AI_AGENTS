"""Flags API endpoints requiring request signing but accepting any nonce value without tracking previously-seen nonces, allowing a captured signed request to be replayed."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("requires_request_signing") and not endpoint.get("tracks_seen_nonces"):
        findings.append({"severity": "high", "issue": "Endpoint requires signed requests but does not track seen nonces, allowing replay."})
    return findings
