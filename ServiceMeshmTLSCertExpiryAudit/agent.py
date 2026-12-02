"""Flags service mesh mTLS certificates whose time until expiry has fallen below the configured minimum warning window."""
from typing import Any


def audit(cert: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    days_until_expiry = cert.get("days_until_expiry", 0)
    min_warning = cert.get("min_warning_days", 0)
    if min_warning and days_until_expiry < min_warning:
        findings.append({"severity": "high", "issue": f"mTLS certificate expires in {days_until_expiry} days, below the {min_warning}-day warning window."})
    return findings
