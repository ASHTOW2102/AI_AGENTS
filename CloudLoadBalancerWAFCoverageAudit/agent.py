"""Flags internet-facing load balancers with no WAF attached, leaving them with no layer-7 filtering against common web attacks."""
from typing import Any


def audit(lb: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if lb.get("is_internet_facing") and not lb.get("waf_attached"):
        findings.append({"severity": "high", "issue": "Internet-facing load balancer has no WAF attached."})
    return findings
