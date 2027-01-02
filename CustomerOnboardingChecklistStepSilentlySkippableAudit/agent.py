"""Audit onboarding checklist steps that can be silently skipped without any record."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("step_can_be_skipped_without_flag", False)
        flag_b = item.get("step_gates_compliance_requirement", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Onboarding step '{name}' can be silently skipped and gates a compliance requirement.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Onboarding step '{name}' can be silently skipped.",
            })
    return findings
