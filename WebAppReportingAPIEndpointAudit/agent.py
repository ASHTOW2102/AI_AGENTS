"""Flags web apps with a CSP/Reporting-API report-to endpoint that is publicly writable with no authentication, allowing a flood of forged violation reports."""
from typing import Any


def audit(reporting_endpoint: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if reporting_endpoint.get("publicly_reachable") and not reporting_endpoint.get("rate_limited"):
        findings.append({"severity": "low", "issue": "Reporting endpoint is publicly reachable with no rate limiting, allowing forged report floods."})
    return findings
