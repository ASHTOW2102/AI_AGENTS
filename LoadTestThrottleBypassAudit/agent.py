"""Flags load test traffic that bypassed rate limiting via a test-only header more than the allowed count."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("bypass_request_count", 0)
    limit = resource.get("max_allowed_bypass_requests")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Rate-limit bypass request count of {value} exceeds the configured limit of {limit}."})
    return findings
