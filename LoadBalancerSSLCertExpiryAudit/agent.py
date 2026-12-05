"""Flags load balancer SSL/TLS certificates that are due to expire within the configured warning window."""
from typing import Any


def audit(certificate: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    days_until_expiry = certificate.get("days_until_expiry", 999)
    warning_days = certificate.get("warning_window_days", 30)
    if days_until_expiry <= warning_days:
        findings.append({"severity": "high", "issue": f"Certificate expires in {days_until_expiry} days, within the {warning_days}-day warning window."})
    return findings
