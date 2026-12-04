"""Flags web responses missing both X-Frame-Options and a frame-ancestors CSP directive, leaving pages embeddable in a malicious iframe for clickjacking."""
from typing import Any


def audit(response: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    headers = response.get("headers", {})
    if "x-frame-options" not in headers and "frame-ancestors" not in headers.get("content-security-policy", ""):
        findings.append({"severity": "medium", "issue": "No X-Frame-Options or CSP frame-ancestors directive; page is embeddable for clickjacking."})
    return findings
