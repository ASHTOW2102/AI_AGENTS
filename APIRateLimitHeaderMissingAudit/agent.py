"""Audit rate-limited API responses for missing rate-limit headers."""
from typing import Any

REQUIRED_HEADERS = {"X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset"}


def audit(endpoints: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for endpoint in endpoints:
        name = endpoint.get("name", "<unknown>")
        is_rate_limited = endpoint.get("is_rate_limited", False)
        present_headers = set(endpoint.get("response_headers", []))

        if not is_rate_limited:
            continue

        missing = REQUIRED_HEADERS - present_headers
        if len(missing) == len(REQUIRED_HEADERS):
            findings.append({
                "severity": "high",
                "issue": f"Rate-limited endpoint '{name}' sends no rate-limit headers at all.",
            })
        elif missing:
            findings.append({
                "severity": "medium",
                "issue": f"Rate-limited endpoint '{name}' is missing header(s): {', '.join(sorted(missing))}.",
            })
    return findings
