"""Audit static-analysis suppression comments for ones left in place long after the original finding would have changed."""
from typing import Any


def audit(suppressions: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for sup in suppressions:
        location = sup.get("location", "<unknown>")
        has_justification_comment = sup.get("has_justification_comment", False)
        age_days = sup.get("age_days", 0)
        rule_severity = sup.get("rule_severity", "low")

        if not has_justification_comment and rule_severity == "critical":
            findings.append({
                "severity": "high",
                "issue": f"Suppression at '{location}' silences a critical rule with no justification comment.",
            })
        elif not has_justification_comment and age_days >= 180:
            findings.append({
                "severity": "medium",
                "issue": f"Suppression at '{location}' has had no justification comment for {age_days}d.",
            })
    return findings
