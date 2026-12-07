"""Flags HTTPS pages that load mixed-origin subresources over plain HTTP instead of relying on the upgrade-insecure-requests CSP directive or rewritten URLs."""
from typing import Any


def audit(page: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    if page.get("served_over_https") and page.get("has_http_subresources") and not page.get("upgrade_insecure_requests_enabled"):
        findings.append({"severity": "medium", "issue": "HTTPS page loads HTTP subresources with no upgrade-insecure-requests directive."})
    return findings
