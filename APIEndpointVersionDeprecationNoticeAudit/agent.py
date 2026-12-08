"""Flags deprecated API endpoint versions that are past their sunset date but still return 200 responses with no deprecation header, giving callers no signal to migrate."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("is_past_sunset_date") and not endpoint.get("returns_deprecation_header"):
        findings.append({"severity": "medium", "issue": "Endpoint is past its sunset date but returns no deprecation header to signal migration."})
    return findings
