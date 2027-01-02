"""Audit service account permission grants broader than what is actually used."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("granted_scope_broader_than_observed_usage", False)
        flag_b = item.get("never_reviewed_against_actual_calls", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Service account '{name}' has unused broad scope never reviewed against actual calls.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Service account '{name}' has unused broad scope.",
            })
    return findings
