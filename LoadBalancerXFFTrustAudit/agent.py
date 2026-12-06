"""Flags backends that trust the X-Forwarded-For header for client IP-based decisions (rate limiting, geo-blocking) without the load balancer stripping any client-supplied value first."""
from typing import Any


def audit(backend: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if backend.get("trusts_xff_for_security_decisions") and not backend.get("load_balancer_strips_client_xff"):
        findings.append({"severity": "high", "issue": "Backend trusts X-Forwarded-For for security decisions without the LB stripping client-supplied values."})
    return findings
