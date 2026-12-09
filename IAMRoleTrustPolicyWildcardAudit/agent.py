"""Flags IAM role trust policies that allow assumption from wildcard principals."""
from typing import Any


def audit(role: dict) -> list[dict[str, str]]:
    findings = []
    trusted = role.get("trusted_principals", [])
    if "*" in trusted:
        findings.append({"severity": "critical", "issue": "Role trust policy allows assumption from any principal ('*')."})
    if role.get("external_id_required") is False and role.get("cross_account"):
        findings.append({"severity": "high", "issue": "Cross-account role does not require an external ID, risking confused-deputy attacks."})
    return findings
