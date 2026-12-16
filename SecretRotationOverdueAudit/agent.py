"""Audit stored secrets for overdue rotation against policy."""
from typing import Any


def audit(secrets: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for secret in secrets:
        name = secret.get("name", "<unknown>")
        age_days = secret.get("age_days", 0)
        rotation_policy_days = secret.get("rotation_policy_days")
        is_privileged = secret.get("is_privileged", False)

        if not rotation_policy_days:
            continue

        if age_days > rotation_policy_days * 2 and is_privileged:
            findings.append({
                "severity": "high",
                "issue": f"Privileged secret '{name}' is {age_days} days old against a {rotation_policy_days}-day policy.",
            })
        elif age_days > rotation_policy_days:
            findings.append({
                "severity": "medium",
                "issue": f"Secret '{name}' is past its {rotation_policy_days}-day rotation policy.",
            })
    return findings
