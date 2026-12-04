"""Flags secrets (API keys, passwords, tokens) that have exceeded their configured maximum rotation age without being rotated."""
from typing import Any


def audit(secret: dict[str, Any]) -> list[dict[str, str]]:
    findings = []
    age_days = secret.get("age_days", 0)
    max_age_days = secret.get("max_rotation_age_days")
    if max_age_days and age_days > max_age_days:
        findings.append({"severity": "medium", "issue": f"Secret is {age_days} days old, exceeding the {max_age_days}-day rotation policy."})
    return findings
