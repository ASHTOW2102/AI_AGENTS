"""Flags API endpoints supporting conditional updates that fail to validate the If-Match ETag header, allowing lost-update race conditions."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("supports_conditional_update") and not endpoint.get("validates_if_match_etag"):
        findings.append({"severity": "medium", "issue": "Endpoint does not validate If-Match ETag, allowing lost-update race conditions."})
    return findings
