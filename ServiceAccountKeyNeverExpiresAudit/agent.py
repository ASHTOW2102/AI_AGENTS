"""Audit service-account credentials for missing expiration."""
from typing import Any


def audit(service_accounts: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for account in service_accounts:
        name = account.get("name", "<unknown>")
        has_expiration = account.get("has_expiration", False)
        grants_write_access = account.get("grants_write_access", False)

        if not has_expiration and grants_write_access:
            findings.append({
                "severity": "high",
                "issue": f"Service account '{name}' has write access and never expires.",
            })
        elif not has_expiration:
            findings.append({
                "severity": "medium",
                "issue": f"Service account '{name}' never expires.",
            })
    return findings
