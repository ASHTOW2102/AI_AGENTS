"""Audit employee laptops for unverified disk encryption status."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("encryption_status_unverified", False)
        flag_b = item.get("holds_customer_data_access", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Device '{name}' has unverified disk encryption and holds customer data access.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Device '{name}' has unverified disk encryption.",
            })
    return findings
