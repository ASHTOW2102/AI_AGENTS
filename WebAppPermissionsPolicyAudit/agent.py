"""Flags pages that use sensitive browser APIs like camera, microphone, or geolocation with no Permissions-Policy header restricting their use."""
from typing import Any


def audit(page: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if page.get("uses_sensitive_browser_apis") and not page.get("permissions_policy_header_present"):
        findings.append({"severity": "medium", "issue": "Page uses sensitive browser APIs with no Permissions-Policy header."})
    return findings
