"""Audit API gateway rate limit keys for reliance on a spoofable client header."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("rate_limit_keyed_on_client_header", False)
        flag_b = item.get("header_not_verified_by_gateway", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Rate limit for route '{name}' keys on a client header that the gateway does not verify.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Rate limit for route '{name}' keys on a client-supplied header.",
            })
    return findings
