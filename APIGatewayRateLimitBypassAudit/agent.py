"""Flags API gateway routes where rate limiting can be bypassed via alternate headers or methods."""
from typing import Any


def audit(route: dict) -> list[dict[str, str]]:
    findings = []
    if route.get("rate_limited") and route.get("trusts_client_ip_header"):
        findings.append({"severity": "high", "issue": "Rate limiting relies on a client-supplied IP header, which can be spoofed."})
    if not route.get("rate_limited") and route.get("sensitive"):
        findings.append({"severity": "critical", "issue": "Sensitive route has no rate limiting configured."})
    return findings
