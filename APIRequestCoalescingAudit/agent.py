"""Flags high-traffic read endpoints with no request coalescing/deduplication, letting a thundering herd of identical concurrent requests all miss cache and hit the backend at once."""
from typing import Any


def audit(endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if endpoint.get("is_high_traffic_read") and not endpoint.get("request_coalescing_enabled"):
        findings.append({"severity": "medium", "issue": "High-traffic read endpoint has no request coalescing, risking a thundering herd on cache miss."})
    return findings
