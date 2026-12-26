"""Audit mobile push notification provider certificates/keys for upcoming expiry."""
from typing import Any


def audit(certs: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for cert in certs:
        name = cert.get("name", "<unknown>")
        days_until_expiry = cert.get("days_until_expiry", 9999)
        platform = cert.get("platform", "<unknown>")
        active_device_count = cert.get("active_device_count", 0)

        if days_until_expiry <= 7 and active_device_count > 0:
            findings.append({
                "severity": "high",
                "issue": f"Push certificate '{name}' for {platform} expires in {days_until_expiry}d, affecting {active_device_count} active devices.",
            })
        elif days_until_expiry <= 30 and active_device_count > 0:
            findings.append({
                "severity": "medium",
                "issue": f"Push certificate '{name}' for {platform} expires in {days_until_expiry}d.",
            })
    return findings
