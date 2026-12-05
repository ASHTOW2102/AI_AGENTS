"""Flags HSTS headers that omit the includeSubDomains directive, leaving subdomains unprotected from downgrade attacks."""
from typing import Any


def audit(response: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    hsts = response.get("headers", {}).get("strict-transport-security", "")
    if hsts and "includesubdomains" not in hsts.lower():
        findings.append({"severity": "medium", "issue": "HSTS header omits includeSubDomains, leaving subdomains unprotected."})
    return findings
