"""Flags sites running a Content-Security-Policy in report-only mode indefinitely instead of enforcing it."""
from typing import Any


def audit(site: dict) -> list[dict[str, str]]:
    findings = []
    if site.get("csp_report_only") and site.get("days_in_report_only", 0) > 60:
        findings.append({"severity": "medium", "issue": "CSP has been in report-only mode for over 60 days without enforcement."})
    if not site.get("csp_configured"):
        findings.append({"severity": "high", "issue": "No Content-Security-Policy configured at all."})
    return findings
