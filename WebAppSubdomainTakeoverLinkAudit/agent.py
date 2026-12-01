"""Flags pages that contain a hyperlink to a deprovisioned subdomain, which an attacker can claim and use to host phishing content under a trusted-looking link."""
from typing import Any


def audit(page: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if page.get("contains_link_to_deprovisioned_subdomain"):
        findings.append({"severity": "high", "issue": "Page links to a deprovisioned subdomain that could be claimed by an attacker."})
    return findings
