"""Audit churn prediction models for stale training data."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("training_data_older_than_policy", False)
        flag_b = item.get("drives_automated_retention_offer", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Model '{name}' has stale training data and drives an automated retention offer.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Model '{name}' has stale training data.",
            })
    return findings
