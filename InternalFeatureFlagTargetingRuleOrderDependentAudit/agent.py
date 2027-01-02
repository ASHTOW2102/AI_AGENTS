"""Audit feature flag targeting rules whose outcome depends on untracked evaluation order."""
from typing import Any


def audit(items: list[dict[str, Any]]) -> list[dict[str, str]]:
    findings = []
    for item in items:
        name = item.get("name", "<unknown>")
        flag_a = item.get("rule_evaluation_order_affects_outcome", False)
        flag_b = item.get("rules_edited_without_order_review", False)

        if flag_a and flag_b:
            findings.append({
                "severity": "high",
                "issue": f"Flag '{name}' targeting rules are order-dependent and edited without order review.",
            })
        elif flag_a:
            findings.append({
                "severity": "medium",
                "issue": f"Flag '{name}' targeting rules are order-dependent.",
            })
    return findings
