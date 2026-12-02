"""Flags bulk-export endpoints with no rate limiting, letting a single client scrape an entire dataset in one unthrottled pass."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("supports_bulk_export") and not endpoint.get("rate_limited"):
        findings.append({"severity": "high", "issue": "Bulk-export endpoint has no rate limiting."})
    return findings
