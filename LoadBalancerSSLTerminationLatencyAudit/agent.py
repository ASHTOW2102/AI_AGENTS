"""Flags load balancer SSL termination whose handshake latency exceeds the configured maximum."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("tls_handshake_ms", 0)
    limit = resource.get("max_handshake_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"TLS handshake latency of {value} exceeds the configured limit of {limit}."})
    return findings
