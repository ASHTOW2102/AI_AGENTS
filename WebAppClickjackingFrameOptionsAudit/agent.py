"""Flags pages with neither an X-Frame-Options header nor a CSP frame-ancestors directive, leaving them embeddable in a malicious clickjacking iframe."""
from typing import Any


def audit(page: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if not page.get("x_frame_options_or_csp_frame_ancestors_set"):
        findings.append({"severity": "high", "issue": "Page has no X-Frame-Options header or CSP frame-ancestors directive."})
    return findings
